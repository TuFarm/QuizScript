# G2: Must-tier interpreter. Tests build the AST by hand (no parser).
import pytest

from quizscript.ast_nodes import BinOp, Num, Option, Question, Quiz, Repeat, Template, Var
from quizscript.common import Pos, QuestionIR, QuizIR
from quizscript.interpreter import run


def P(line, col=1):
    return Pos(line, col)


def tmpl(*parts, line=1):
    return Template(list(parts), P(line))


def option(text, correct, line):
    return Option(tmpl(text, line=line), correct, P(line))


def question(text, points, options, line):
    return Question(tmpl(text, line=line), Num(points, P(line, 2)), options, P(line))


def test_run_two_questions():
    quiz = Quiz("Calculus 1", [
        question("Đạo hàm của x^{2} là", 2, [
            option("2^x", False, 2),
            option("2x", True, 3),
            option("x^(4)", False, 4),
        ], line=1),
        question("Đạo hàm của x^{3} là", 1, [
            option("3x^{2}", True, 6),
            option("x^{3}", False, 7),
        ], line=5),
    ], P(1))
    assert run(quiz) == QuizIR("Calculus 1", [
        QuestionIR(1, "Đạo hàm của x^{2} là", 2.0, ["2^x", "2x", "x^(4)"], 1),
        QuestionIR(2, "Đạo hàm của x^{3} là", 1.0, ["3x^{2}", "x^{3}"], 0),
    ])


def test_template_parts_are_joined():
    q = Question(
        Template(["Đạo hàm của ", "x^{2} là"], P(1)),
        Num(2, P(1, 2)),
        [option("2x", True, 2), option("2^x", False, 3)],
        P(1),
    )
    ir = run(Quiz("T", [q], P(1)))
    assert ir.questions[0].text == "Đạo hàm của x^{2} là"


def test_question_inside_repeat_is_emitted_once():
    inner = question("câu trong vòng", 1, [
        option("a", False, 3),
        option("b", True, 4),
    ], line=2)
    quiz = Quiz("T", [Repeat(Num(3, P(5)), [inner], P(6))], P(1))
    ir = run(quiz)
    assert [q.number for q in ir.questions] == [1]
    assert ir.questions[0].text == "câu trong vòng"
    assert ir.questions[0].correct_index == 1


def test_seed_does_not_change_must_tier_output():
    q = question("câu", 2, [option("a", True, 2), option("b", False, 3)], line=1)
    quiz = Quiz("T", [q], P(1))
    assert run(quiz, seed=1) == run(quiz, seed=99) == run(quiz)


def test_template_hole_is_left_for_g5():
    q = Question(
        Template(["x^", BinOp("-", Var("a", P(2)), Num(1, P(2)), P(2))], P(1)),
        Num(2, P(1, 2)),
        [option("a", True, 3), option("b", False, 4)],
        P(1),
    )
    with pytest.raises(NotImplementedError):
        run(Quiz("T", [q], P(1)))
