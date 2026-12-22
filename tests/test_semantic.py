# G1: Must-tier semantic checks. Tests build the AST by hand (no parser).
from quizscript.ast_nodes import BinOp, Num, Option, Question, Quiz, Repeat, Template, Var
from quizscript.common import Pos
from quizscript.semantic import check


def P(line, col=1):
    return Pos(line, col)


def tmpl(text, line):
    return Template([text], P(line))


def option(text, correct, line):
    return Option(tmpl(text, line), correct, P(line))


def question(options, points=2, line=1, text="Đạo hàm của x^{2} là"):
    return Question(tmpl(text, line), Num(points, P(line, 2)), options, P(line))


def quiz(*body):
    return Quiz("Calculus 1", list(body), P(1))


def codes(node):
    return [d.code for d in check(node)]


def test_valid_quiz_has_no_diagnostics():
    q = question([
        option("2^x", False, 2),
        option("2x", True, 3),
        option("x^(4)", False, 4),
    ])
    assert check(quiz(q)) == []


def test_e001_no_correct():
    q = question([option("2^x", False, 2), option("2x", False, 3)], line=5)
    diags = check(quiz(q))
    assert [d.code for d in diags] == ["E001"]
    assert diags[0].level == "error" and diags[0].pos == P(5)


def test_e001_two_correct():
    q = question([option("2^x", True, 2), option("2x", True, 3)], line=6)
    diags = check(quiz(q))
    assert [d.code for d in diags] == ["E001"]
    assert diags[0].pos == P(6)


def test_e002_one_option():
    q = question([option("2x", True, 2)], line=7)
    diags = check(quiz(q))
    assert [d.code for d in diags] == ["E002"]
    assert diags[0].pos == P(7)


def test_e003_zero_and_negative_point():
    zero = question([option("a", False, 2), option("b", True, 3)], points=0, line=8)
    negative = question([option("a", False, 5), option("b", True, 6)], points=-1, line=9)
    assert [(d.code, d.pos) for d in check(quiz(zero))] == [("E003", P(8, 2))]
    assert [(d.code, d.pos) for d in check(quiz(negative))] == [("E003", P(9, 2))]


def test_e003_ignores_non_constant_points():
    points = BinOp("+", Num(1, P(2)), Var("n", P(3)), P(4))
    q = Question(
        tmpl("câu", 1),
        points,
        [option("a", False, 5), option("b", True, 6)],
        P(1),
    )
    assert codes(quiz(q)) == []


def test_e004_same_text_ignores_case_and_whitespace():
    q = question([
        option("2x", False, 2),
        option("  2X  ", True, 3),
        option("x^(4)", False, 4),
    ], line=10)
    diags = check(quiz(q))
    assert [(d.code, d.pos) for d in diags] == [("E004", P(3))]


def test_e004_collapses_inner_whitespace():
    q = question([
        option("hello world", False, 2),
        option("Hello   World", True, 3),
    ])
    assert codes(quiz(q)) == ["E004"]


def test_e004_skips_templates_with_holes():
    hole = Template(["x^", BinOp("-", Var("a", P(2)), Num(1, P(2)), P(2))], P(2))
    plain = Template(["x^"], P(3))
    q = Question(
        tmpl("câu", 1),
        Num(2, P(1, 2)),
        [Option(hole, True, P(2)), Option(plain, False, P(3)), option("khác", False, 4)],
        P(1),
    )
    assert codes(quiz(q)) == []


def test_w005_empty_quiz():
    diags = check(quiz())
    assert [(d.level, d.code, d.pos) for d in diags] == [("warning", "W005", P(1))]


def test_questions_inside_repeat_are_checked():
    inner = question([option("2x", True, 3), option("2x", False, 4)], line=2)
    body = Repeat(Num(3, P(5)), [inner], P(6))
    diags = check(quiz(body))
    assert [d.code for d in diags] == ["E004"]
    assert all(d.code != "W005" for d in diags)


def test_collects_every_diagnostic():
    bad = question([option("2x", False, 2)], points=0, line=4)
    also = question([
        option("A", True, 6),
        option("a", True, 7),
    ], line=5)
    assert codes(quiz(bad, also)) == ["E001", "E002", "E003", "E001", "E004"]
