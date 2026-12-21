# quizscript/semantic.py
# Owner: Giao Bảo. Tasks: G1 (Must: E001-E004, W005), G4 (Should: E101-E104, W101).
# Visitor over the AST, same shape as the lecturer's Sample_Code/CodeRunner.py.
from .ast_nodes import *
from .common import Diagnostic


class StaticChecker:
    # TODO(G1): one visit<ClassName>(self, ast, param) per AST class in ast_nodes.py.
    #   Hint (lecturer's Sample_Code/CodeRunner.py): visitBinaryOp calls ctx.left.accept(self)
    #   and ctx.right.accept(self) to walk the children.
    #   Hint (plan, "Mã lỗi semantic"): collect every Diagnostic, don't stop at the first;
    #   in G4 `param` can carry the current scope (symbol table).
    pass


def check(quiz: Quiz) -> list[Diagnostic]:
    """Contract: check(quiz) -> list[Diagnostic]. Empty list means the quiz is valid."""
    # TODO(G1)
    #   Hint (lecturer's Sample_Code/run.py, runCode): create the visitor, then ast.accept(visitor).
    raise NotImplementedError("G1: check")
