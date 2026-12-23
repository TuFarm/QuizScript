# T3, T5, T6: source text -> AST.
import pytest

from quizscript.ast_nodes import BinOp, Call, Let, Num, Option, Question, Quiz, Repeat, Template, Var
from quizscript.common import Pos, QuizSyntaxError
from quizscript.parser import parse


def expr(source: str) -> str:
    """AST string of an expression, parsed as the value of a let."""
    return str(parse('quiz "Q" { let x = ' + source + " }").body[0].expr)


def parts(string: str) -> list:
    """Template.parts of a question text. `string` is written as in the .qz file, without quotes."""
    quiz = parse('quiz "Q" { question "' + string + '" point 1 { option "A" endline } }')
    return quiz.body[0].text.parts


def test_must_example_matches_handmade_ast():
    source = (
        '# đề mẫu\n'
        'quiz "Calculus 1" {\n'
        '  question "Đạo hàm của x^{2} là" point 2 {\n'
        '    option "2^x" endline\n'
        '    option "2x" correct endline\n'
        '  }\n'
        '}\n'
    )
    assert parse(source) == Quiz("Calculus 1", [
        Question(Template(["Đạo hàm của x^{2} là"], Pos(3, 11)), Num(2, Pos(3, 40)), [
            Option(Template(["2^x"], Pos(4, 11)), False, Pos(4, 4)),
            Option(Template(["2x"], Pos(5, 11)), True, Pos(5, 4)),
        ], Pos(3, 2)),
    ], Pos(2, 0))


def test_let_and_nested_repeat():
    quiz = parse('quiz "Q" { let n = 1.5 repeat n { repeat 2 { let a = 1 } } }')
    let, outer = quiz.body
    assert isinstance(let, Let) and let.expr.value == 1.5
    assert isinstance(outer, Repeat) and isinstance(outer.body[0], Repeat)
    assert isinstance(outer.body[0].body[0], Let)


@pytest.mark.parametrize("source, expected", [
    ("2+3*4", 'BinOp("+",Num(2),BinOp("*",Num(3),Num(4)))'),
    ("2*3+4", 'BinOp("+",BinOp("*",Num(2),Num(3)),Num(4))'),
    ("10-3-2", 'BinOp("-",BinOp("-",Num(10),Num(3)),Num(2))'),
    ("8/4*2", 'BinOp("*",BinOp("/",Num(8),Num(4)),Num(2))'),
    ("(a+1)*2", 'BinOp("*",BinOp("+",Var(a),Num(1)),Num(2))'),
    ("random(2, 9)", "Call(random,[Num(2),Num(9)])"),
    ("f()", "Call(f,[])"),
])
def test_expressions(source, expected):
    assert expr(source) == expected


def test_template_splits_holes_with_exact_positions():
    # quiz "Q" { question "x^${a-1}" ...   the string starts at column 20, `a` at column 25
    text, hole = parts("x^${a-1}")
    assert text == "x^"
    assert hole == BinOp("-", Var("a", Pos(1, 25)), Num(1, Pos(1, 27)), Pos(1, 25))


@pytest.mark.parametrize("string, expected", [
    ("", [""]),
    ("x^{2} # not a comment", ["x^{2} # not a comment"]),
    (r"say \"hi\" \\ bye", ['say "hi" \\ bye']),
])
def test_plain_strings(string, expected):
    assert parts(string) == expected


def test_holes_next_to_each_other():
    first, second, tail = parts("${a}${random(1, 2)}!")
    assert isinstance(first, Var) and isinstance(second, Call) and tail == "!"


def test_bom_is_ignored():
    assert parse('\ufeffquiz "Q" { }').title == "Q"


@pytest.mark.parametrize("source, pos", [
    ('quiz "Q" {\n  question "A" point 1 {\n    option "B" correct\n  }\n}', Pos(4, 2)),   # no endline
    ('quiz "Q" { } extra', Pos(1, 13)),
    ('quiz "Q" { @ }', Pos(1, 11)),                                 # lexer error
    ('quiz "Q" { let x = f(1,) }', Pos(1, 23)),
    ('quiz "Q" {\n question "x^${a-}" point 1 { option "B" endline } }', Pos(2, 17)),   # inside ${...}
])
def test_syntax_error_position(source, pos):
    with pytest.raises(QuizSyntaxError) as error:
        parse(source)
    assert error.value.pos == pos
