# quizscript/common.py
# CONTRACT FILE - only Tuấn Tú may edit. Announce every change to the whole team.
from dataclasses import dataclass


@dataclass
class Pos:
    line: int
    col: int


class QuizSyntaxError(Exception):      # raised by the parser on bad syntax
    def __init__(self, message: str, pos: Pos):
        super().__init__(message)
        self.message, self.pos = message, pos


class QuizRuntimeError(Exception):     # raised by the interpreter at run time (e.g. division by zero)
    def __init__(self, message: str, pos: Pos):
        super().__init__(message)
        self.message, self.pos = message, pos


@dataclass
class Diagnostic:
    level: str        # "error" or "warning"
    code: str         # "E001", "W101", ...
    message: str
    pos: Pos


@dataclass
class QuestionIR:
    number: int       # starts at 1
    text: str
    points: float
    options: list[str]
    correct_index: int  # starts at 0


@dataclass
class QuizIR:
    title: str
    questions: list[QuestionIR]
