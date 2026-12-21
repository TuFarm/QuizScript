# quizscript/parser.py
# Owner: Tuấn Tú. Tasks: T3 (Must), T6 (Should: split ${...} into Template.parts).
# Parse tree -> AST, in the style of the lecturer's Sample_Code/ASTGeneration.py.
from .ast_nodes import *
from .common import Pos, QuizSyntaxError

# TODO(T3): import the generated lexer / parser / visitor once T2 is done (python run.py gen).
#   Hint (lecturer's Sample_Code/run.py, runTest): Lexer(...) -> CommonTokenStream -> Parser,
#   then parser.removeErrorListeners() / addErrorListener(...).

# TODO(T3): an ErrorListener that raises QuizSyntaxError(message, Pos(line, col)).
#   Hint (lecturer's Sample_Code/run.py, CustomErrorListener): override syntaxError(...).
#   The lecturer's version prints + exit(1); the plan's contract says to raise instead.

# TODO(T3): class ASTGeneration(<generated visitor>) with one visit<Rule> per grammar rule.
#   Hint (lecturer's Sample_Code/ASTGeneration.py): `ctx.expression().accept(self)`,
#   `if ctx.Add():` for an optional token, `node.getText()` for a token's text.


def parse(text: str) -> Quiz:
    """Contract: parse(text) -> Quiz. Raises QuizSyntaxError on bad syntax."""
    # TODO(T3)
    raise NotImplementedError("T3: parse")
