# quizscript/semantic.py
# Owner: Gia Bảo. Tasks: G1 (Must: E001-E004, W005), G4 (Should: E101-E104, W101).
# Visitor over the AST, same shape as the lecturer's Lab 9 CodeRunner.
# `param` is the current Scope (lexical scope chain).
from .ast_nodes import *
from .common import Diagnostic


class Scope:
    """One block of bindings. Lookup walks parent scopes, so inner names hide outer ones."""

    def __init__(self, parent=None):
        self.parent = parent
        self.bindings = {}  # name -> [used, pos]

    def declare(self, name, pos) -> bool:
        if name in self.bindings:
            return False
        self.bindings[name] = [False, pos]
        return True

    def resolve(self, name) -> bool:
        scope = self
        while scope is not None:
            if name in scope.bindings:
                scope.bindings[name][0] = True
                return True
            scope = scope.parent
        return False

    def unused(self):
        return [pos for used, pos in self.bindings.values() if not used]


def _plain_text(template: Template) -> str | None:
    """Text used by E004. None when the template still has ${...} holes."""
    if not all(isinstance(part, str) for part in template.parts):
        return None
    return " ".join("".join(template.parts).split()).casefold()


class StaticChecker:
    def __init__(self):
        self.diagnostics: list[Diagnostic] = []
        self._question_count = 0

    def visitQuiz(self, ctx: Quiz, param):
        for stmt in ctx.body:
            stmt.accept(self, param)
        if self._question_count == 0:
            self.diagnostics.append(Diagnostic(
                "warning", "W005", "quiz has no questions", ctx.pos))
        self._warn_unused(param)

    def visitLet(self, ctx: Let, param):
        # The name is visible only after this let, through the end of the block.
        ctx.expr.accept(self, param)
        if not param.declare(ctx.name, ctx.pos):
            self.diagnostics.append(Diagnostic(
                "error", "E102", f"variable {ctx.name} is already declared in this scope", ctx.pos))

    def visitRepeat(self, ctx: Repeat, param):
        # `count` belongs to the outer scope. The body is a new nested scope.
        ctx.count.accept(self, param)
        if isinstance(ctx.count, Num) and ctx.count.value <= 0:
            self.diagnostics.append(Diagnostic(
                "error", "E104", "repeat count must be greater than 0", ctx.count.pos))
        inner = Scope(param)
        for stmt in ctx.body:
            stmt.accept(self, inner)
        self._warn_unused(inner)

    def visitQuestion(self, ctx: Question, param):
        self._question_count += 1
        ctx.text.accept(self, param)
        ctx.points.accept(self, param)
        for option in ctx.options:
            option.accept(self, param)

        correct = sum(1 for option in ctx.options if option.correct)
        if correct != 1:
            self.diagnostics.append(Diagnostic(
                "error", "E001", "question must have exactly one correct option", ctx.pos))
        if len(ctx.options) < 2:
            self.diagnostics.append(Diagnostic(
                "error", "E002", "question must have at least two options", ctx.pos))
        if isinstance(ctx.points, Num) and ctx.points.value <= 0:
            self.diagnostics.append(Diagnostic(
                "error", "E003", "point must be greater than 0", ctx.points.pos))
        self._duplicate_options(ctx)

    def visitOption(self, ctx: Option, param):
        ctx.text.accept(self, param)

    def visitTemplate(self, ctx: Template, param):
        for part in ctx.parts:
            if not isinstance(part, str):
                part.accept(self, param)

    def visitNum(self, ctx: Num, param):
        return None

    def visitVar(self, ctx: Var, param):
        if not param.resolve(ctx.name):
            self.diagnostics.append(Diagnostic(
                "error", "E101", f"undefined variable {ctx.name}", ctx.pos))

    def visitBinOp(self, ctx: BinOp, param):
        ctx.left.accept(self, param)
        ctx.right.accept(self, param)
        if ctx.op == "/" and isinstance(ctx.right, Num) and ctx.right.value == 0:
            self.diagnostics.append(Diagnostic(
                "error", "E104", "division by zero", ctx.pos))

    def visitCall(self, ctx: Call, param):
        for arg in ctx.args:
            arg.accept(self, param)
        if ctx.name != "random" or len(ctx.args) != 2:
            self.diagnostics.append(Diagnostic(
                "error", "E103", "only random(lo, hi) is allowed", ctx.pos))
            return
        lo, hi = ctx.args
        if isinstance(lo, Num) and isinstance(hi, Num) and lo.value > hi.value:
            self.diagnostics.append(Diagnostic(
                "error", "E104", "random range is empty", ctx.pos))

    def _duplicate_options(self, ctx: Question):
        seen: set[str] = set()
        for option in ctx.options:
            key = _plain_text(option.text)
            if key is None:
                continue
            if key in seen:
                self.diagnostics.append(Diagnostic(
                    "error", "E004", "duplicate option text", option.pos))
            else:
                seen.add(key)

    def _warn_unused(self, scope: Scope):
        for pos in scope.unused():
            self.diagnostics.append(Diagnostic(
                "warning", "W101", "variable is declared but never used", pos))


def check(quiz: Quiz) -> list[Diagnostic]:
    """Contract: check(quiz) -> list[Diagnostic]. Empty list means the quiz is valid."""
    checker = StaticChecker()
    quiz.accept(checker, Scope())
    return checker.diagnostics
