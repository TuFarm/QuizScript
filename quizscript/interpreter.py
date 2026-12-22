# quizscript/interpreter.py
# Owner: Gia Bảo. Tasks: G2 (Must: AST -> QuizIR), G5 (Should: env, expr, random, repeat, ${}).
# Same shape as the lecturer's Sample_Code/CodeRunner.py: one visit<ClassName> per AST class.
from .ast_nodes import *
from .common import QuestionIR, QuizIR, QuizRuntimeError


def _questions_from(result):
    if result is None:
        return []
    if isinstance(result, QuestionIR):
        return [result]
    return result


class CodeRunner:
    def __init__(self, seed: int | None = None):
        # G5 creates random.Random(seed) once. G2 does not use it.
        self.seed = seed
        self._number = 0

    def visitQuiz(self, ast: Quiz, param):
        questions = []
        for stmt in ast.body:
            questions.extend(_questions_from(stmt.accept(self, param)))
        return QuizIR(ast.title, questions)

    def visitLet(self, ast: Let, param):
        # G5 binds the name. A let produces no question.
        return None

    def visitRepeat(self, ast: Repeat, param):
        # G5 evaluates count and runs the body that many times. G2 walks it once.
        questions = []
        for stmt in ast.body:
            questions.extend(_questions_from(stmt.accept(self, param)))
        return questions

    def visitQuestion(self, ast: Question, param):
        self._number += 1
        text = ast.text.accept(self, param)
        points = float(ast.points.accept(self, param))
        options = []
        correct_index = None
        for index, option in enumerate(ast.options):
            rendered, is_correct = option.accept(self, param)
            options.append(rendered)
            if is_correct:
                correct_index = index
        if correct_index is None:
            raise QuizRuntimeError("question has no correct option", ast.pos)
        return QuestionIR(self._number, text, points, options, correct_index)

    def visitOption(self, ast: Option, param):
        return ast.text.accept(self, param), ast.correct

    def visitTemplate(self, ast: Template, param):
        parts = []
        for part in ast.parts:
            if not isinstance(part, str):
                raise NotImplementedError("G5: template interpolation")
            parts.append(part)
        return "".join(parts)

    def visitNum(self, ast: Num, param):
        return ast.value

    def visitVar(self, ast: Var, param):
        raise NotImplementedError("G5: variables")

    def visitBinOp(self, ast: BinOp, param):
        raise NotImplementedError("G5: expressions")

    def visitCall(self, ast: Call, param):
        raise NotImplementedError("G5: random")


def run(quiz: Quiz, seed: int | None = None) -> QuizIR:
    """Contract: run(quiz, seed) -> QuizIR. May raise QuizRuntimeError."""
    return quiz.accept(CodeRunner(seed))
