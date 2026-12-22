# quizscript/interpreter.py
# Owner: Gia Bảo. Tasks: G2 (Must: AST -> QuizIR), G5 (Should: env, expr, random, repeat, ${}).
# Same shape as the lecturer's Lab 9 CodeRunner: visitBinOp evaluates both sides,
# visitCall evaluates every argument, then applies the operation.
# `param` is the current Env.
import random

from .ast_nodes import *
from .common import QuestionIR, QuizIR, QuizRuntimeError


class Env:
    """Chain of scopes. Each repeat iteration gets a fresh child; lets do not leak out."""

    def __init__(self, parent=None):
        self.parent = parent
        self.values = {}

    def define(self, name, value):
        self.values[name] = value

    def get(self, name):
        if name in self.values:
            return self.values[name]
        if self.parent is not None:
            return self.parent.get(name)
        raise KeyError(name)


def _questions_from(result):
    if result is None:
        return []
    if isinstance(result, QuestionIR):
        return [result]
    return result


def _format_value(value) -> str:
    """3.0 -> '3'. Other numbers keep at most 4 decimal places, without trailing zeros."""
    number = float(value)
    if number.is_integer():
        return str(int(number))
    return f"{round(number, 4):.4f}".rstrip("0").rstrip(".")


def _as_int(value, pos: Pos) -> int:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or (
        isinstance(value, float) and not value.is_integer()
    ):
        raise QuizRuntimeError("expected an integer", pos)
    return int(value)


class CodeRunner:
    def __init__(self, seed: int | None = None):
        # One generator for the whole run, so one seed replays the same quiz.
        self.rng = random.Random(seed)
        self._number = 0

    def visitQuiz(self, ctx: Quiz, param):
        questions = []
        for stmt in ctx.body:
            questions.extend(_questions_from(stmt.accept(self, param)))
        return QuizIR(ctx.title, questions)

    def visitLet(self, ctx: Let, param):
        param.define(ctx.name, ctx.expr.accept(self, param))
        return None

    def visitRepeat(self, ctx: Repeat, param):
        # Evaluate count once, in the outer environment, then run the body that many times.
        count = _as_int(ctx.count.accept(self, param), ctx.count.pos)
        if count <= 0:
            raise QuizRuntimeError("repeat count must be greater than 0", ctx.count.pos)
        questions = []
        for _ in range(count):
            inner = Env(param)
            for stmt in ctx.body:
                questions.extend(_questions_from(stmt.accept(self, inner)))
        return questions

    def visitQuestion(self, ctx: Question, param):
        self._number += 1
        text = ctx.text.accept(self, param)
        points = float(ctx.points.accept(self, param))
        options = []
        correct_index = None
        for index, option in enumerate(ctx.options):
            rendered, is_correct = option.accept(self, param)
            options.append(rendered)
            if is_correct:
                correct_index = index
        if correct_index is None:
            raise QuizRuntimeError("question has no correct option", ctx.pos)
        return QuestionIR(self._number, text, points, options, correct_index)

    def visitOption(self, ctx: Option, param):
        return ctx.text.accept(self, param), ctx.correct

    def visitTemplate(self, ctx: Template, param):
        parts = []
        for part in ctx.parts:
            if isinstance(part, str):
                parts.append(part)
            else:
                parts.append(_format_value(part.accept(self, param)))
        return "".join(parts)

    def visitNum(self, ctx: Num, param):
        return ctx.value

    def visitVar(self, ctx: Var, param):
        try:
            return param.get(ctx.name)
        except KeyError:
            raise QuizRuntimeError(f"undefined variable {ctx.name}", ctx.pos)

    def visitBinOp(self, ctx: BinOp, param):
        left = ctx.left.accept(self, param)
        right = ctx.right.accept(self, param)
        if ctx.op == "+":
            return left + right
        elif ctx.op == "-":
            return left - right
        elif ctx.op == "*":
            return left * right
        elif ctx.op == "/":
            if right == 0:
                raise QuizRuntimeError("division by zero", ctx.pos)
            return left / right
        raise QuizRuntimeError(f"unknown operator {ctx.op}", ctx.pos)

    def visitCall(self, ctx: Call, param):
        args = [arg.accept(self, param) for arg in ctx.args]
        if ctx.name != "random" or len(args) != 2:
            raise QuizRuntimeError("only random(lo, hi) is allowed", ctx.pos)
        lo = _as_int(args[0], ctx.pos)
        hi = _as_int(args[1], ctx.pos)
        if lo > hi:
            raise QuizRuntimeError("random range is empty", ctx.pos)
        return self.rng.randint(lo, hi)


def run(quiz: Quiz, seed: int | None = None) -> QuizIR:
    """Contract: run(quiz, seed) -> QuizIR. May raise QuizRuntimeError."""
    return quiz.accept(CodeRunner(seed), Env())
