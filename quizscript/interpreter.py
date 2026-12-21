# quizscript/interpreter.py
# Owner: Giao Bảo. Tasks: G2 (Must: AST -> QuizIR), G5 (Should: env, expr, random, repeat, ${}).
# Same shape as the lecturer's Sample_Code/CodeRunner.py: one visit<ClassName> per AST class.
from .ast_nodes import *
from .common import QuestionIR, QuizIR, QuizRuntimeError


class CodeRunner:
    # TODO(G2): visit<ClassName>(self, ast, param) methods that build the QuizIR.
    #   Hint (lecturer's Sample_Code/CodeRunner.py): visitBinaryOp evaluates left/right with
    #   accept(self) and then applies + - * /; visitInteger returns node.value.
    #   Hint (plan, G2/G5): question numbers run from 1 across the whole quiz; `param` can carry
    #   the environment; the same seed must give the same quiz.
    pass


def run(quiz: Quiz, seed: int | None = None) -> QuizIR:
    """Contract: run(quiz, seed) -> QuizIR. May raise QuizRuntimeError."""
    # TODO(G2)
    #   Hint (lecturer's Sample_Code/run.py, runCode): code_runner = CodeRunner(); ast.accept(code_runner).
    raise NotImplementedError("G2: run")
