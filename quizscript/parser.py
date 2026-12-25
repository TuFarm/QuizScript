# quizscript/parser.py
# Owner: Tuấn Tú. Tasks: T3 (Must), T6 (Should: split ${...} into Template.parts).
# Parse tree -> AST, in the style of the lecturer's Sample_Code/ASTGeneration.py.
import re

from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener

from .ast_nodes import *
from .common import Pos, QuizSyntaxError
from .generated.QuizScriptLexer import QuizScriptLexer
from .generated.QuizScriptParser import QuizScriptParser
from .generated.QuizScriptVisitor import QuizScriptVisitor

HOLE = re.compile(r"\$\{([^}]*)\}")   # ${expression}


class RaisingErrorListener(ErrorListener):
    """Raise on the first error instead of printing it like ANTLR's default listener."""

    def __init__(self, start: Pos):
        self.start = start

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        raise QuizSyntaxError(msg, shift(self.start, line, column))


def shift(start: Pos, line: int, col: int) -> Pos:
    """Position in the .qz file of (line, col) in a text that begins at `start`."""
    if line == 1:
        return Pos(start.line, start.col + col)
    return Pos(start.line + line - 1, col)


def make_parser(text: str, start: Pos) -> QuizScriptParser:
    lexer = QuizScriptLexer(InputStream(text))
    parser = QuizScriptParser(CommonTokenStream(lexer))
    # Both can fail: the lexer on unknown characters, the parser on wrong token order.
    for recognizer in (lexer, parser):
        recognizer.removeErrorListeners()
        recognizer.addErrorListener(RaisingErrorListener(start))
    return parser


def unescape(raw: str) -> str:
    return re.sub(r'\\(["\\])', r"\1", raw)   # \" -> "   and   \\ -> \


class ASTGeneration(QuizScriptVisitor):
    """One visit method per grammar rule."""

    def __init__(self, start: Pos):
        self.start = start   # (1, 0) for a file, or where the ${...} expression begins

    def pos(self, token) -> Pos:
        return shift(self.start, token.line, token.column)

    def visitQuiz(self, ctx: QuizScriptParser.QuizContext):
        title = unescape(ctx.STRING().getText()[1:-1])
        return Quiz(title, [s.accept(self) for s in ctx.stmt()], self.pos(ctx.start))

    def visitStmt(self, ctx: QuizScriptParser.StmtContext):
        return ctx.getChild(0).accept(self)   # let, repeat or question

    def visitLet(self, ctx: QuizScriptParser.LetContext):
        return Let(ctx.ID().getText(), ctx.expression().accept(self), self.pos(ctx.start))

    def visitRepeat(self, ctx: QuizScriptParser.RepeatContext):
        return Repeat(ctx.expression().accept(self), [s.accept(self) for s in ctx.stmt()], self.pos(ctx.start))

    def visitQuestion(self, ctx: QuizScriptParser.QuestionContext):
        return Question(self.template(ctx.STRING().symbol), ctx.expression().accept(self),
                        [o.accept(self) for o in ctx.option()], self.pos(ctx.start))

    def visitOption(self, ctx: QuizScriptParser.OptionContext):
        return Option(self.template(ctx.STRING().symbol), ctx.correct() is not None, self.pos(ctx.start))

    # ----- expressions -----
    # Same three layers as the lab's Sample.g4: expression -> term -> factor.
    def visitExpression(self, ctx: QuizScriptParser.ExpressionContext):
        if ctx.expression():
            sign = "+" if ctx.Add() else "-"
            left = ctx.expression().accept(self)
            right = ctx.term().accept(self)
            return BinOp(sign, left, right, self.pos(ctx.start))
        return ctx.term().accept(self)

    def visitTerm(self, ctx: QuizScriptParser.TermContext):
        if ctx.term():
            sign = "*" if ctx.Mul() else "/"
            left = ctx.term().accept(self)
            right = ctx.factor().accept(self)
            return BinOp(sign, left, right, self.pos(ctx.start))
        return ctx.factor().accept(self)

    def visitFactor(self, ctx: QuizScriptParser.FactorContext):
        if ctx.expression():
            return ctx.expression().accept(self)   # ( ... ): the tree shape already keeps the grouping
        if ctx.call():
            return ctx.call().accept(self)
        if ctx.NUM():
            text = ctx.NUM().getText()
            return Num(float(text) if "." in text else int(text), self.pos(ctx.start))
        return Var(ctx.ID().getText(), self.pos(ctx.start))

    def visitCall(self, ctx: QuizScriptParser.CallContext):
        return Call(ctx.ID().getText(), [e.accept(self) for e in ctx.expression()], self.pos(ctx.start))

    def visitExprOnly(self, ctx: QuizScriptParser.ExprOnlyContext):
        return ctx.expression().accept(self)

    # ----- strings -----
    def template(self, token) -> Template:
        """Split "x^${a-1}" into ["x^", BinOp(...)]."""
        start = self.pos(token)
        raw = token.text[1:-1]   # drop the quotes
        parts = []
        end = 0                  # where the previous hole ended
        for hole in HOLE.finditer(raw):
            if hole.start() > end:
                parts.append(unescape(raw[end:hole.start()]))
            # +1 for the opening quote; a STRING never spans lines, so only the column moves
            inner = Pos(start.line, start.col + 1 + hole.start(1))
            tree = make_parser(hole.group(1), inner).exprOnly()
            parts.append(tree.accept(ASTGeneration(inner)))
            end = hole.end()
        if end < len(raw) or not parts:   # `not parts` keeps [""] for an empty string
            parts.append(unescape(raw[end:]))
        return Template(parts, start)


def parse(text: str) -> Quiz:
    """Contract: parse(text) -> Quiz. Raises QuizSyntaxError on bad syntax."""
    text = text.removeprefix("\ufeff")   # BOM added by some Windows editors
    start = Pos(1, 0)                    # ANTLR counts lines from 1 and columns from 0
    return make_parser(text, start).quiz().accept(ASTGeneration(start))
