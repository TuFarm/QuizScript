# quizscript/semantic.py
# Owner: Gia Bảo. Tasks: G1 (Must: E001-E004, W005), G4 (Should: E101-E104, W101).
# Visitor over the AST, same shape as the lecturer's Sample_Code/CodeRunner.py.
from .ast_nodes import *
from .common import Diagnostic


def _plain_text(template: Template) -> str | None:
    """Text used by E004. None when the template still has ${...} holes (Should tier)."""
    if not all(isinstance(part, str) for part in template.parts):
        return None
    # strip, collapse whitespace, ignore case
    return " ".join("".join(template.parts).split()).casefold()


class StaticChecker:
    def __init__(self):
        self.diagnostics: list[Diagnostic] = []
        self._question_count = 0

    def visitQuiz(self, ast: Quiz, param):
        for stmt in ast.body:
            stmt.accept(self, param)
        if self._question_count == 0:
            self.diagnostics.append(Diagnostic(
                "warning", "W005", "quiz has no questions", ast.pos))

    def visitLet(self, ast: Let, param):
        # G4 will check the binding. G1 only walks the expression.
        ast.expr.accept(self, param)

    def visitRepeat(self, ast: Repeat, param):
        # Count is checked in the outer scope later (G4). Questions inside still count.
        ast.count.accept(self, param)
        for stmt in ast.body:
            stmt.accept(self, param)

    def visitQuestion(self, ast: Question, param):
        self._question_count += 1
        ast.text.accept(self, param)
        ast.points.accept(self, param)
        for option in ast.options:
            option.accept(self, param)

        correct = sum(1 for option in ast.options if option.correct)
        if correct != 1:
            self.diagnostics.append(Diagnostic(
                "error", "E001", "question must have exactly one correct option", ast.pos))
        if len(ast.options) < 2:
            self.diagnostics.append(Diagnostic(
                "error", "E002", "question must have at least two options", ast.pos))
        if isinstance(ast.points, Num) and ast.points.value <= 0:
            self.diagnostics.append(Diagnostic(
                "error", "E003", "point must be greater than 0", ast.points.pos))
        self._duplicate_options(ast)

    def visitOption(self, ast: Option, param):
        ast.text.accept(self, param)

    def visitTemplate(self, ast: Template, param):
        for part in ast.parts:
            if not isinstance(part, str):
                part.accept(self, param)

    def visitNum(self, ast: Num, param):
        return None

    def visitVar(self, ast: Var, param):
        return None

    def visitBinOp(self, ast: BinOp, param):
        ast.left.accept(self, param)
        ast.right.accept(self, param)

    def visitCall(self, ast: Call, param):
        for arg in ast.args:
            arg.accept(self, param)

    def _duplicate_options(self, ast: Question):
        seen: set[str] = set()
        for option in ast.options:
            key = _plain_text(option.text)
            if key is None:
                continue
            if key in seen:
                self.diagnostics.append(Diagnostic(
                    "error", "E004", "duplicate option text", option.pos))
            else:
                seen.add(key)


def check(quiz: Quiz) -> list[Diagnostic]:
    """Contract: check(quiz) -> list[Diagnostic]. Empty list means the quiz is valid."""
    checker = StaticChecker()
    quiz.accept(checker)
    return checker.diagnostics
