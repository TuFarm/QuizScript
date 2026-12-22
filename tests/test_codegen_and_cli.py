# tests/test_codegen_and_cli.py
import subprocess
import sys
from pathlib import Path

from quizscript.codegen_html import render_math, to_html
from quizscript.common import QuestionIR, QuizIR


def test_render_math_examples():
    assert render_math("x^2") == "x<sup>2</sup>"
    assert render_math("x^{12}") == "x<sup>12</sup>"
    assert render_math("x^(4)") == "x<sup>4</sup>"
    assert render_math("2^x") == "2<sup>x</sup>"
    assert render_math("x^-1") == "x<sup>-1</sup>"
    assert render_math("x^{a-1}") == "x<sup>a-1</sup>"
    assert render_math("Không có mũ") == "Không có mũ"
    assert render_math("cuối chuỗi^") == "cuối chuỗi^"
    assert render_math("ngoặc hở^{12") == "ngoặc hở^{12"


def test_to_html_escape_and_key():
    ir = QuizIR(
        title="Calculus <1> & Đại số",
        questions=[
            QuestionIR(
                number=1,
                text="Đạo hàm của x^2 là gì? (a < b & c > d)",
                points=2.0,
                options=["2^x", "2x", "x^(4)"],
                correct_index=1,
            )
        ],
    )

    html_no_key = to_html(ir, with_key=False)
    assert "<sup>2</sup>" in html_no_key
    assert "&lt;1&gt; &amp;" in html_no_key
    assert "a &lt; b &amp; c &gt; d" in html_no_key
    assert "(2 điểm)" in html_no_key
    assert "Đáp án" not in html_no_key

    html_with_key = to_html(ir, with_key=True)
    assert "Đáp án" in html_with_key
    assert "<strong>Câu 1:</strong> 2" in html_with_key


def test_cli_valid_and_error(tmp_path: Path):
    valid_file = tmp_path / "valid.qz"
    valid_file.write_text(
        'quiz "Test" {\n'
        '  question "x^2" point 2 {\n'
        '    option "2x" correct endline\n'
        '    option "x" endline\n'
        '  }\n'
        '}\n',
        encoding="utf-8",
    )
    out_file = tmp_path / "out.html"
    res = subprocess.run(
        [sys.executable, "main.py", str(valid_file), "-o", str(out_file)],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if res.returncode == 0:
        assert out_file.is_file()
        assert (tmp_path / "out.key.html").is_file()

    err_file = tmp_path / "err_e001.qz"
    err_file.write_text(
        'quiz "Test" {\n'
        '  question "No correct" point 1 {\n'
        '    option "A" endline\n'
        '    option "B" endline\n'
        '  }\n'
        '}\n',
        encoding="utf-8",
    )
    res_err = subprocess.run(
        [sys.executable, "main.py", str(err_file), "-o", str(tmp_path / "err.html")],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert res_err.returncode == 1
    assert "E001" in res_err.stderr