# quizscript/ast_nodes.py
# CONTRACT FILE - only Tuấn Tú may edit. Announce every change to the whole team.
# Style follows the lab's ASTUtils.py: every node has accept(v, param) that calls
# v.visit<ClassName>(self, param), so semantic / interpreter are visitor classes.
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Union

from .common import Pos


def printlist(lst, f=str, start="[", sepa=",", end="]"):
    return start + sepa.join(f(i) for i in lst) + end


class AST(ABC):
    @abstractmethod
    def accept(self, v, param=None):
        pass


@dataclass
class Num(AST):
    value: int | float
    pos: Pos

    def __str__(self):
        return "Num(" + str(self.value) + ")"

    def accept(self, v, param=None):
        return v.visitNum(self, param)


@dataclass
class Var(AST):
    name: str
    pos: Pos

    def __str__(self):
        return "Var(" + self.name + ")"

    def accept(self, v, param=None):
        return v.visitVar(self, param)


@dataclass
class BinOp(AST):
    op: str           # "+" "-" "*" "/"
    left: "Expr"
    right: "Expr"
    pos: Pos

    def __str__(self):
        return "BinOp(\"" + self.op + "\"," + str(self.left) + "," + str(self.right) + ")"

    def accept(self, v, param=None):
        return v.visitBinOp(self, param)


@dataclass
class Call(AST):
    name: str         # only "random"
    args: list["Expr"]
    pos: Pos

    def __str__(self):
        return "Call(" + self.name + "," + printlist(self.args) + ")"

    def accept(self, v, param=None):
        return v.visitCall(self, param)


Expr = Union[Num, Var, BinOp, Call]


@dataclass
class Template(AST):  # string with ${...} holes
    parts: list       # each part is a str or an Expr
    pos: Pos

    def __str__(self):
        return "Template(" + printlist(self.parts, f=lambda p: repr(p) if isinstance(p, str) else str(p)) + ")"

    def accept(self, v, param=None):
        return v.visitTemplate(self, param)


@dataclass
class Let(AST):
    name: str
    expr: Expr
    pos: Pos

    def __str__(self):
        return "Let(" + self.name + "," + str(self.expr) + ")"

    def accept(self, v, param=None):
        return v.visitLet(self, param)


@dataclass
class Option(AST):
    text: Template
    correct: bool
    pos: Pos

    def __str__(self):
        return "Option(" + str(self.text) + "," + str(self.correct) + ")"

    def accept(self, v, param=None):
        return v.visitOption(self, param)


@dataclass
class Question(AST):
    text: Template
    points: Expr
    options: list[Option]
    pos: Pos

    def __str__(self):
        return "Question(" + str(self.text) + "," + str(self.points) + "," + printlist(self.options) + ")"

    def accept(self, v, param=None):
        return v.visitQuestion(self, param)


@dataclass
class Repeat(AST):
    count: Expr
    body: list        # list of Let, Repeat, Question
    pos: Pos

    def __str__(self):
        return "Repeat(" + str(self.count) + "," + printlist(self.body) + ")"

    def accept(self, v, param=None):
        return v.visitRepeat(self, param)


@dataclass
class Quiz(AST):
    title: str
    body: list        # list of Let, Repeat, Question
    pos: Pos

    def __str__(self):
        return "Quiz(" + repr(self.title) + "," + printlist(self.body) + ")"

    def accept(self, v, param=None):
        return v.visitQuiz(self, param)
