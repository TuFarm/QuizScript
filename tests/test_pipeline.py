import os
from pathlib import Path

from quizscript.codegen_html import to_html
from quizscript.common import QuizIR
from quizscript.interpreter import run
from quizscript.parser import parse
from quizscript.semantic import check

TESTS_DIR = Path(__file__).resolve().parent
PARAM_EXAMPLE = TESTS_DIR.parent / "examples" / "02_param.qz"
GOLDEN_PATH = TESTS_DIR / "golden" / "02_param_seed42.html"


def _run_param_example(seed: int) -> QuizIR:
    quiz = parse(PARAM_EXAMPLE.read_text(encoding="utf-8"))
    errors = [diagnostic for diagnostic in check(quiz) if diagnostic.level == "error"]
    assert not errors
    return run(quiz, seed=seed)


def test_same_seed_produces_same_quiz_ir_and_html() -> None:
    first = _run_param_example(42)
    second = _run_param_example(42)

    assert first == second
    assert to_html(first, with_key=False) == to_html(second, with_key=False)


def test_different_seed_changes_quiz_ir() -> None:
    assert _run_param_example(42) != _run_param_example(43)


def test_param_html_matches_golden() -> None:
    html = to_html(_run_param_example(42), with_key=False)
    if os.environ.get("UPDATE_GOLDEN") == "1":
        GOLDEN_PATH.parent.mkdir(parents=True, exist_ok=True)
        GOLDEN_PATH.write_text(html, encoding="utf-8", newline="\n")

    assert GOLDEN_PATH.is_file(), "Missing golden file. Run this test with UPDATE_GOLDEN=1."
    assert html == GOLDEN_PATH.read_text(encoding="utf-8")
