
import argparse
import sys
from pathlib import Path

from quizscript.codegen_html import to_html
from quizscript.common import QuizRuntimeError, QuizSyntaxError
from quizscript.interpreter import run
from quizscript.parser import parse
from quizscript.semantic import check


def _format_diagnostic(filepath: str, line: int, col: int, level: str, code: str, message: str) -> str:
    return f"{filepath}:{line}:{col}: {level} {code}: {message}"


def _derive_key_path(out_path: Path) -> Path:
    """Turn out.html into out.key.html in the same directory."""
    if out_path.suffix.lower() == ".html":
        return out_path.with_name(f"{out_path.stem}.key.html")
    return out_path.with_name(f"{out_path.name}.key.html")


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Compile a QuizScript (.qz) file into HTML.")
    ap.add_argument("input", help="Path to the input .qz file")
    ap.add_argument("-o", "--output", default=None, help="Output HTML path (default: <input>.html)")
    ap.add_argument("--seed", type=int, default=None, help="Random seed for reproducible quizzes")
    ap.add_argument("--no-key", action="store_true", help="Do not generate the answer key HTML file")
    return ap


def main(argv: list[str] | None = None) -> int:
    ap = build_parser()
    args = ap.parse_args(argv)

    input_path = Path(args.input)
    if not input_path.is_file():
        print(f"Không tìm thấy file: {input_path}", file=sys.stderr)
        return 1

    text = input_path.read_text(encoding="utf-8")

    # 1. Parse
    try:
        quiz = parse(text)
    except QuizSyntaxError as exc:
        print(
            _format_diagnostic(str(input_path), exc.pos.line, exc.pos.col, "error", "SYNTAX", exc.message),
            file=sys.stderr,
        )
        return 1

    # 2. Semantic check
    diags = check(quiz)
    has_error = False
    for d in diags:
        print(
            _format_diagnostic(str(input_path), d.pos.line, d.pos.col, d.level, d.code, d.message),
            file=sys.stderr,
        )
        if d.level == "error":
            has_error = True

    if has_error:
        return 1

    # 3. Interpret
    try:
        ir = run(quiz, seed=args.seed)
    except QuizRuntimeError as exc:
        print(
            _format_diagnostic(str(input_path), exc.pos.line, exc.pos.col, "error", "RUNTIME", exc.message),
            file=sys.stderr,
        )
        return 1

    # 4. Generate HTML
    out_path = Path(args.output) if args.output else input_path.with_suffix(".html")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(to_html(ir, with_key=False), encoding="utf-8")
    print(f"Đã tạo: {out_path}")

    if not args.no_key:
        key_path = _derive_key_path(out_path)
        key_path.write_text(to_html(ir, with_key=True), encoding="utf-8")
        print(f"Đã tạo: {key_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())