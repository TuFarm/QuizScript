import re
from pathlib import Path

import pytest

from quizscript.common import QuizSyntaxError
from quizscript.parser import parse
from quizscript.semantic import check

EXAMPLES_DIR = Path(__file__).resolve().parents[1] / "examples"
EXAMPLE_FILES = sorted(EXAMPLES_DIR.rglob("*.qz"))


@pytest.mark.parametrize("path", EXAMPLE_FILES, ids=lambda path: path.name)
def test_example(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    first_line = text.partition("\n")[0]
    header = re.fullmatch(r"# expect: (OK|SYNTAX|[EW][0-9]{3})", first_line)
    assert header is not None, f"{path.name}: expected '# expect: <CODE>' on the first line"
    expected = header.group(1)

    if expected == "SYNTAX":
        with pytest.raises(QuizSyntaxError):
            parse(text)
        return

    diagnostics = check(parse(text))
    if expected == "OK":
        errors = [diagnostic for diagnostic in diagnostics if diagnostic.level == "error"]
        assert not errors
    else:
        codes = [diagnostic.code for diagnostic in diagnostics]
        assert expected in codes
