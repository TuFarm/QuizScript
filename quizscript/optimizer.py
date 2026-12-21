# quizscript/optimizer.py
# Owner: Đức Dũng. BACKUP task - start only after Checkpoint 2 (21/12).
# Constant folding on the AST and duplicate-question removal on the IR.
# Hint (plan, Backup of Dũng): the full prompt. Walk the AST like the lecturer's Sample_Code/CodeRunner.py.
from .ast_nodes import Quiz
from .common import QuizIR


def fold_constants(quiz: Quiz) -> Quiz:
    """Replace BinOp(Num, Num) by Num. Returns a NEW tree; never fold division by 0."""
    raise NotImplementedError("Backup: fold_constants")


def dedupe_questions(ir: QuizIR) -> QuizIR:
    """Drop questions with identical text + option set, then renumber from 1."""
    raise NotImplementedError("Backup: dedupe_questions")


def count_nodes(quiz: Quiz) -> int:
    """Count AST nodes, for the report line 'AST went from X to Y nodes'."""
    raise NotImplementedError("Backup: count_nodes")
