# G2 and G5: interpreter. Tests build the AST by hand (no parser).
import re

import pytest

from quizscript.ast_nodes import BinOp, Call, Let, Num, Option, Question, Quiz, Repeat, Template, Var
from quizscript.common import Pos, QuestionIR, QuizIR, QuizRuntimeError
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


def test_repeat_three_emits_three_questions():
    inner = question("câu trong vòng", 1, [
        option("a", False, 3),
        option("b", True, 4),
    ], line=2)
    quiz = Quiz("T", [Repeat(Num(3, P(5)), [inner], P(6))], P(1))
    ir = run(quiz)
    assert [(q.number, q.text, q.correct_index) for q in ir.questions] == [
        (1, "câu trong vòng", 1),
        (2, "câu trong vòng", 1),
        (3, "câu trong vòng", 1),
    ]


def test_seed_does_not_change_must_tier_output():
    q = question("câu", 2, [option("a", True, 2), option("b", False, 3)], line=1)
    quiz = Quiz("T", [q], P(1))
    assert run(quiz, seed=1) == run(quiz, seed=99) == run(quiz)


def test_template_interpolation_and_number_format():
    a = Var("a", P(2))
    q = Question(
        Template(["x^", BinOp("-", a, Num(1, P(2)), P(2))], P(1)),
        Num(2, P(1, 2)),
        [option("a", True, 3), option("b", False, 4)],
        P(1),
    )
    quiz = Quiz("T", [Let("a", Num(5, P(5)), P(5)), q], P(1))
    assert run(quiz).questions[0].text == "x^4"

    shown = Question(
        Template([
            Var("x", P(6)), "-", Var("y", P(7)), "-", Var("z", P(8)),
        ], P(6)),
        Var("x", P(6)),
        [option("a", True, 9), option("b", False, 10)],
        P(6),
    )
    formatted = Quiz("T", [
        Let("x", Num(3.0, P(1)), P(1)),
        Let("y", Num(1.23456, P(2)), P(2)),
        Let("z", Num(1.2, P(3)), P(3)),
        shown,
    ], P(1))
    ir = run(formatted)
    assert ir.questions[0].text == "3-1.2346-1.2"
    assert ir.questions[0].points == 3.0


def _param_quiz():
    a = Var("a", P(3))
    question_node = Question(
        Template(["Đạo hàm của x^", a, " là"], P(4)),
        Num(2, P(4, 2)),
        [
            Option(Template([a, "x^", BinOp("-", a, Num(1, P(5)), P(5))], P(5)), True, P(5)),
            Option(Template(["x^", BinOp("-", a, Num(1, P(6)), P(6))], P(6)), False, P(6)),
            Option(Template([a, "x^", BinOp("+", a, Num(1, P(7)), P(7))], P(7)), False, P(7)),
        ],
        P(4),
    )
    inner = Let("a", Call("random", [Num(2, P(2)), Num(9, P(2))], P(2)), P(2))
    repeat = Repeat(Var("n", P(8)), [inner, question_node], P(8))
    outer = Let("n", Num(3, P(1)), P(1))
    return Quiz("Calculus 1", [outer, repeat], P(1))


def test_same_seed_replays_parameterized_quiz():
    quiz = _param_quiz()
    first = run(quiz, seed=42)
    second = run(quiz, seed=42)
    assert first == second
    assert [q.number for q in first.questions] == [1, 2, 3]
    for item in first.questions:
        match = re.fullmatch(r"Đạo hàm của x\^(\d) là", item.text)
        assert match is not None
        value = int(match.group(1))
        assert 2 <= value <= 9
        assert item.options == [f"{value}x^{value - 1}", f"x^{value - 1}", f"{value}x^{value + 1}"]
        assert item.correct_index == 0
        assert item.points == 2.0
    assert run(quiz, seed=42) != run(quiz, seed=7)


def test_repeat_count_is_read_once_and_inner_let_does_not_leak():
    inner_let = Let("n", Num(0, P(3)), P(3))
    inner_q = question("câu", 1, [option("a", True, 4), option("b", False, 5)], line=4)
    repeat = Repeat(Var("n", P(2)), [inner_let, inner_q], P(2))
    leaked = Question(
        Template([Var("a", P(9))], P(8)),
        Num(1, P(8, 2)),
        [option("a", True, 10), option("b", False, 11)],
        P(8),
    )
    counted = Quiz("T", [Let("n", Num(2, P(1)), P(1)), repeat], P(1))
    assert [q.number for q in run(counted).questions] == [1, 2]

    hidden = Let("a", Num(1, P(6)), P(6))
    body = Repeat(Num(1, P(7)), [hidden], P(7))
    with pytest.raises(QuizRuntimeError) as caught:
        run(Quiz("T", [body, leaked], P(1)))
    assert caught.value.pos == P(9)


def test_runtime_errors_carry_position():
    divided = Let("x", BinOp("/", Num(1, P(2)), BinOp("-", Num(1, P(3)), Num(1, P(3)), P(3)), P(4)), P(4))
    with pytest.raises(QuizRuntimeError) as divided_error:
        run(Quiz("T", [divided], P(1)))
    assert divided_error.value.pos == P(4)

    repeat = Repeat(Num(0, P(5)), [
        question("câu", 1, [option("a", True, 6), option("b", False, 7)], line=6),
    ], P(5))
    with pytest.raises(QuizRuntimeError) as repeat_error:
        run(Quiz("T", [repeat], P(1)))
    assert repeat_error.value.pos == P(5)
