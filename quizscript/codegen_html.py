# quizscript/codegen_html.py
import html
import re
from .common import QuizIR

# Match ^ followed by: {...}, (...), or an alphanumeric/dot token optionally starting with + or -
_MATH_SUP_RE = re.compile(r"\^(?:\{([^}]+)\}|\(([^)]+)\)|([+-]?[A-Za-z0-9.]+))")


def render_math(text: str) -> str:
    """Convert caret superscript notation (^2, ^{12}, ^(4), ^x, ^-1) into HTML <sup> tags."""
    def _replace(match: re.Match) -> str:
        exp = match.group(1) or match.group(2) or match.group(3)
        return f"<sup>{exp}</sup>"

    return _MATH_SUP_RE.sub(_replace, text)