# quizscript/codegen_html.py
# Owner: Hữu Ninh. Tasks: N1 (to_html), N2 (render_math), N5 (polish answer key).
# Turns QuizIR into one self-contained, printable HTML5 page.
import html

from .common import QuizIR


def render_math(text: str) -> str:
    """Turn ^ exponents into <sup>: x^2, x^{12}, x^(4), 2^x, x^-1. Input is already HTML-escaped."""
    # TODO(N2)  Hint (plan, prompt N2): the full list of cases to support.
    raise NotImplementedError("N2: render_math")


def to_html(ir: QuizIR, with_key: bool = False) -> str:
    """Contract: to_html(ir, with_key) -> full HTML page. with_key=True marks answers + adds 'Đáp án'."""
    # TODO(N1)  Hint (plan, prompt N1): escape user text with html.escape BEFORE render_math;
    #   embed CSS incl. @media print.
    raise NotImplementedError("N1: to_html")
