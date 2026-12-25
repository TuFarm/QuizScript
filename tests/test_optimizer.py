# Backup: optimizer tests (constant folding, duplicate question removal, AST node count).
import copy
from pathlib import Path

from quizscript.ast_nodes import (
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
from quizscript.common import Pos, QuestionIR, QuizIR
from quizscript.interpreter import run
from quizscript.optimizer import count_nodes, dedupe_questions, fold_constants
from quizscript.parser import parse
from quizscript.semantic import check


def P(line=1, col=0):
    return Pos(line, col)


def test_fold_constants_recursively_across_all_ast_positions():
    quiz = Quiz(
        "Optimization",
        [
            Let("x", BinOp("+", Num(2, P(2, 10)), Num(3, P(2, 14)), P(2, 10)), P(2, 2)),
            Repeat(
                BinOp("*", Num(1, P(3, 9)), BinOp("+", Num(1, P(3, 13)), Num(2, P(3, 17)), P(3, 13)), P(3, 9)),
                [
                    Let(
                        "a",
                        Call(
                            "random",
                            [
                                BinOp("+", Num(1, P(4, 19)), Num(1, P(4, 23)), P(4, 19)),
                                BinOp("*", Num(3, P(4, 26)), Num(3, P(4, 30)), P(4, 26)),
                            ],
                            P(4, 12),
                        ),
                        P(4, 4),
                    ),
                    Question(
                        Template(["Kết quả của ", BinOp("/", Num(6, P(5, 29)), Num(4, P(5, 33)), P(5, 29))], P(5, 13)),
                        BinOp("-", Num(5, P(5, 44)), Num(3, P(5, 48)), P(5, 44)),
                        [
                            Option(Template(["x^", BinOp("+", Num(2, P(6, 17)), Num(3, P(6, 21)), P(6, 17))], P(6, 13)), True, P(6, 6)),
                            Option(Template(["x^", BinOp("+", Var("a", P(7, 17)), BinOp("*", Num(2, P(7, 21)), Num(3, P(7, 25)), P(7, 21)), P(7, 17))], P(7, 13)), False, P(7, 6)),
                        ],
                        P(5, 4),
                    ),
                ],
                P(3, 2),
            ),
        ],
        P(1, 0),
    )

    snapshot = copy.deepcopy(quiz)
    folded = fold_constants(quiz)

    # Original AST must remain untouched.
    assert quiz == snapshot
    assert folded is not quiz

    let_x, repeat = folded.body
    assert let_x.expr == Num(5, P(2, 10))
    assert repeat.count == Num(3, P(3, 9))

    let_a, question = repeat.body
    assert let_a.expr == Call("random", [Num(2, P(4, 19)), Num(9, P(4, 26))], P(4, 12))
    assert question.text.parts == ["Kết quả của ", Num(1.5, P(5, 29))]
    assert question.points == Num(2, P(5, 44))
    assert question.options[0].text.parts == ["x^", Num(5, P(6, 17))]
    # Non-constant left side stays BinOp, while constant right sub-expression still folds.
    assert question.options[1].text.parts == [
        "x^",
        BinOp("+", Var("a", P(7, 17)), Num(6, P(7, 21)), P(7, 17)),
    ]

    # Behavior must match before and after folding.
    assert run(folded, seed=42) == run(quiz, seed=42)


def test_fold_constants_keeps_division_by_zero_for_semantic_check():
    quiz = parse(
        'quiz "DivZero" {\n'
        '  question "Test ${10 / (2 - 2)}" point 1 / 0 {\n'
        '    option "A" correct endline\n'
        '    option "B" endline\n'
        '  }\n'
        '}\n'
    )
    folded = fold_constants(quiz)

    question = folded.body[0]
    assert isinstance(question.points, BinOp)
    assert question.points.op == "/"
    assert question.points.right == Num(0, question.points.right.pos)

    # Inner (2 - 2) folded to 0, while outer division by 0 stays unfolded so E104 catches it.
    hole = question.text.parts[1]
    assert isinstance(hole, BinOp)
    assert hole.op == "/"
    assert hole.right == Num(0, hole.right.pos)

    codes = [d.code for d in check(folded)]
    assert codes == ["E104", "E104"]


def test_dedupe_questions_removes_identical_and_reordered_option_sets():
    ir = QuizIR(
        title="Calculus 1",
        questions=[
            QuestionIR(1, "Đạo hàm của x^2?", 2.0, ["2x", "x", "2"], 0),
            QuestionIR(2, "Đạo hàm của x^3?", 2.0, ["3x^2", "x^2"], 0),
            # Exact duplicate of question 1
            QuestionIR(3, "Đạo hàm của x^2?", 2.0, ["2x", "x", "2"], 0),
            # Same text and same set of options in a different order
            QuestionIR(4, "Đạo hàm của x^2?", 2.0, ["2", "2x", "x"], 1),
            # Same text but different option set -> kept
            QuestionIR(5, "Đạo hàm của x^2?", 2.0, ["2x", "x^2"], 0),
        ],
    )
    snapshot = copy.deepcopy(ir)
    deduped = dedupe_questions(ir)

    # Original IR must remain untouched.
    assert ir == snapshot
    assert deduped is not ir
    assert deduped == QuizIR(
        title="Calculus 1",
        questions=[
            QuestionIR(1, "Đạo hàm của x^2?", 2.0, ["2x", "x", "2"], 0),
            QuestionIR(2, "Đạo hàm của x^3?", 2.0, ["3x^2", "x^2"], 0),
            QuestionIR(3, "Đạo hàm của x^2?", 2.0, ["2x", "x^2"], 0),
        ],
    )


def test_dedupe_questions_on_param_example_seed42():
    # examples/02_param.qz with seed=42 draws a = [3, 2, 6, 5, 5], so questions 4 and 5 duplicate.
    source = (Path(__file__).resolve().parents[1] / "examples" / "02_param.qz").read_text(encoding="utf-8")
    ir = run(parse(source), seed=42)
    assert len(ir.questions) == 5

    deduped = dedupe_questions(ir)
    assert len(deduped.questions) == 4
    assert [q.number for q in deduped.questions] == [1, 2, 3, 4]


def test_count_nodes_before_and_after_constant_folding():
    # Quiz(1) + Let(1) + BinOp(1) + Num(1) + BinOp(1) + Num(1) + Num(1) = 7 nodes
    quiz = parse('quiz "Count" { let x = 2 + 3 * 4 }')
    before = count_nodes(quiz)
    folded = fold_constants(quiz)
    after = count_nodes(folded)

    # After folding: Quiz(1) + Let(1) + Num(14)(1) = 3 nodes
    assert before == 7
    assert after == 3
    assert folded.body[0].expr.value == 14
