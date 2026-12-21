# main.py - QuizScript command line.
# Owner: Hữu Ninh. Task: N3 (Backup: --pdf, --shuffle).
# Usage: python main.py <input.qz> [-o out.html] [--seed N] [--no-key]
import sys

from quizscript.codegen_html import to_html
from quizscript.common import Diagnostic, QuizRuntimeError, QuizSyntaxError
from quizscript.interpreter import run
from quizscript.parser import parse
from quizscript.semantic import check


def main(argv: list[str] | None = None) -> int:
    # TODO(N3)
    #   Hint (lecturer's Sample_Code/run.py, main): read sys.argv and dispatch; we use argparse instead.
    #   Hint (plan, "luồng trong main.py" + prompt N3): errors printed as
    #   <file>:<line>:<col>: error E001: <message>, then exit code 1.
    #   Hint (plan, risk "Lỗi tiếng Việt"): Windows consoles are not UTF-8 by default.
    #   Hint (Claude): a .qz saved by Notepad may start with a BOM.
    raise NotImplementedError("N3: main")


if __name__ == "__main__":
    sys.exit(main())
