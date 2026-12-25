# quizscript/optimizer.py
# Owner: Đức Dũng. BACKUP task - Code Optimization (constant folding & duplicate removal).
# Walks the AST using the Visitor pattern, matching semantic.py and interpreter.py.
from .ast_nodes import (
    AST,
    BinOp,
    Call,
    Let,
    Num,
    Option,
    Question,
    Quiz,
    Repeat,
    Template,
    Var,
)
from .common import Pos, QuestionIR, QuizIR


def _copy_pos(pos: Pos) -> Pos:
    return Pos(pos.line, pos.col)


class ConstantFolder:
    """Bottom-up AST visitor that folds constant arithmetic expressions into a new tree."""

    def visitQuiz(self, ctx: Quiz, param=None) -> Quiz:
        return Quiz(
            ctx.title,
            [stmt.accept(self, param) for stmt in ctx.body],
            _copy_pos(ctx.pos),
        )

    def visitLet(self, ctx: Let, param=None) -> Let:
        return Let(ctx.name, ctx.expr.accept(self, param), _copy_pos(ctx.pos))

    def visitRepeat(self, ctx: Repeat, param=None) -> Repeat:
        return Repeat(
            ctx.count.accept(self, param),
            [stmt.accept(self, param) for stmt in ctx.body],
            _copy_pos(ctx.pos),
        )

    def visitQuestion(self, ctx: Question, param=None) -> Question:
        return Question(
            ctx.text.accept(self, param),
            ctx.points.accept(self, param),
            [option.accept(self, param) for option in ctx.options],
            _copy_pos(ctx.pos),
        )

    def visitOption(self, ctx: Option, param=None) -> Option:
        return Option(ctx.text.accept(self, param), ctx.correct, _copy_pos(ctx.pos))

    def visitTemplate(self, ctx: Template, param=None) -> Template:
        parts = [
            part if isinstance(part, str) else part.accept(self, param)
            for part in ctx.parts
        ]
        return Template(parts, _copy_pos(ctx.pos))

    def visitNum(self, ctx: Num, param=None) -> Num:
        return Num(ctx.value, _copy_pos(ctx.pos))

    def visitVar(self, ctx: Var, param=None) -> Var:
        return Var(ctx.name, _copy_pos(ctx.pos))

    def visitCall(self, ctx: Call, param=None) -> Call:
        # Never fold calls such as random(lo, hi), only fold constant sub-expressions in args.
        return Call(
            ctx.name,
            [arg.accept(self, param) for arg in ctx.args],
            _copy_pos(ctx.pos),
        )

    def visitBinOp(self, ctx: BinOp, param=None):
        left = ctx.left.accept(self, param)
        right = ctx.right.accept(self, param)
        pos = _copy_pos(ctx.pos)

        if isinstance(left, Num) and isinstance(right, Num):
            if ctx.op == "+":
                return Num(left.value + right.value, pos)
            if ctx.op == "-":
                return Num(left.value - right.value, pos)
            if ctx.op == "*":
                return Num(left.value * right.value, pos)
            if ctx.op == "/":
                # Keep division by zero unfolded so semantic analysis / runtime reports it.
                if right.value == 0:
                    return BinOp(ctx.op, left, right, pos)
                return Num(left.value / right.value, pos)

        return BinOp(ctx.op, left, right, pos)


class NodeCounter:
    """AST visitor that counts every AST node in the tree."""

    def visitQuiz(self, ctx: Quiz, param=None) -> int:
        return 1 + sum(stmt.accept(self, param) for stmt in ctx.body)

    def visitLet(self, ctx: Let, param=None) -> int:
        return 1 + ctx.expr.accept(self, param)

    def visitRepeat(self, ctx: Repeat, param=None) -> int:
        return 1 + ctx.count.accept(self, param) + sum(
            stmt.accept(self, param) for stmt in ctx.body
        )

    def visitQuestion(self, ctx: Question, param=None) -> int:
        return (
            1
            + ctx.text.accept(self, param)
            + ctx.points.accept(self, param)
            + sum(option.accept(self, param) for option in ctx.options)
        )

    def visitOption(self, ctx: Option, param=None) -> int:
        return 1 + ctx.text.accept(self, param)

    def visitTemplate(self, ctx: Template, param=None) -> int:
        return 1 + sum(
            part.accept(self, param) for part in ctx.parts if isinstance(part, AST)
        )

    def visitNum(self, ctx: Num, param=None) -> int:
        return 1

    def visitVar(self, ctx: Var, param=None) -> int:
        return 1

    def visitCall(self, ctx: Call, param=None) -> int:
        return 1 + sum(arg.accept(self, param) for arg in ctx.args)

    def visitBinOp(self, ctx: BinOp, param=None) -> int:
        return 1 + ctx.left.accept(self, param) + ctx.right.accept(self, param)


def fold_constants(quiz: Quiz) -> Quiz:
    """Replace BinOp(Num, Num) by Num. Returns a NEW tree; never fold division by 0."""
    return quiz.accept(ConstantFolder())


def dedupe_questions(ir: QuizIR) -> QuizIR:
    """Drop questions with identical text + option set, then renumber from 1."""
    seen: set[tuple[str, frozenset[str]]] = set()
    unique: list[QuestionIR] = []

    for question in ir.questions:
        signature = (question.text, frozenset(question.options))
        if signature in seen:
            continue
        seen.add(signature)
        unique.append(
            QuestionIR(
                number=len(unique) + 1,
                text=question.text,
                points=question.points,
                options=list(question.options),
                correct_index=question.correct_index,
            )
        )

    return QuizIR(title=ir.title, questions=unique)


def count_nodes(quiz: Quiz) -> int:
    """Count AST nodes, for the report line 'AST went from X to Y nodes'."""
    return quiz.accept(NodeCounter())
