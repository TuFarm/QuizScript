from random import Random

import pytest

from quizscript.ast_nodes import BinOp, Call, Expr, Let, Num, Option, Question, Quiz, Repeat, Template, Var
from quizscript.common import Pos
from quizscript.interpreter import run
from quizscript.semantic import check

POS = Pos(line=1, col=0)


def _question(
    *parts: str | Expr,
    points: Expr | None = None,
    answer: Template | None = None,
) -> Question:
    return Question(
        text=Template(list(parts) or ["Question"], POS),
        points=Num(1, POS) if points is None else points,
        options=[
            Option(Template(["Yes"], POS) if answer is None else answer, True, POS),
            Option(Template(["No"], POS), False, POS),
        ],
        pos=POS,
    )


@pytest.mark.parametrize(
    ("body", "expected"),
    [
        pytest.param(
            [Let("value", Var("missing", POS), POS), _question()],
            "E101",
            id="undefined-in-let",
        ),
        pytest.param(
            [
                Repeat(
                    Var("count", POS),
                    [Let("count", Num(2, POS), POS), _question(points=Var("count", POS))],
                    POS,
                ),
            ],
            "E101",
            id="repeat-count-cannot-see-body",
        ),
        pytest.param(
            [_question("Value ", Var("missing", POS))],
            "E101",
            id="undefined-in-question-template",
        ),
        pytest.param(
            [_question(answer=Template(["Value ", Var("missing", POS)], POS))],
            "E101",
            id="undefined-in-option-template",
        ),
        pytest.param(
            [
                Repeat(
                    Num(1, POS),
                    [
                        Let("value", Num(1, POS), POS),
                        Let("value", Num(2, POS), POS),
                        _question(points=Var("value", POS)),
                    ],
                    POS,
                ),
            ],
            "E102",
            id="redefine-in-repeat",
        ),
        pytest.param(
            [_question(points=Call("unknown", [Num(2, POS), Num(9, POS)], POS))],
            "E103",
            id="unknown-function",
        ),
        pytest.param(
            [_question(points=Call("random", [Num(2, POS), Num(9, POS), Num(10, POS)], POS))],
            "E103",
            id="random-too-many-arguments",
        ),
        pytest.param(
            [Repeat(Num(0, POS), [_question()], POS)],
            "E104",
            id="zero-repeat-count",
        ),
        pytest.param(
            [Repeat(Num(-1, POS), [_question()], POS)],
            "E104",
            id="negative-repeat-count",
        ),
        pytest.param(
            [_question(points=BinOp("/", Num(1, POS), Num(0, POS), POS))],
            "E104",
            id="division-by-zero",
        ),
    ],
)
def test_should_diagnostic(body: list[Let | Repeat | Question], expected: str) -> None:
    diagnostics = check(Quiz("Invalid quiz", body, POS))
    errors = [diagnostic.code for diagnostic in diagnostics if diagnostic.level == "error"]
    assert errors == [expected]


def test_repeat_has_fresh_scope_and_can_shadow_outer_variable() -> None:
    quiz = Quiz(
        "Scope",
        [
            Let("count", Num(2, POS), POS),
            Let("value", Num(5, POS), POS),
            Repeat(
                Var("count", POS),
                [
                    _question("Before ", Var("value", POS), points=Var("count", POS)),
                    Let("value", BinOp("+", Var("count", POS), Num(1, POS), POS), POS),
                    _question("After ", Var("value", POS), points=Var("value", POS)),
                ],
                POS,
            ),
            _question("Outside ", Var("value", POS), points=Var("value", POS)),
        ],
        POS,
    )

    assert check(quiz) == []
    ir = run(quiz)
    assert [(question.text, question.points) for question in ir.questions] == [
        ("Before 5", 2),
        ("After 3", 3),
        ("Before 5", 2),
        ("After 3", 3),
        ("Outside 5", 5),
    ]


def test_repeat_draws_from_one_seeded_random_sequence() -> None:
    quiz = Quiz(
        "Seed",
        [
            Repeat(
                Num(5, POS),
                [
                    Let("value", Call("random", [Num(2, POS), Num(9, POS)], POS), POS),
                    _question("Draw ", Var("value", POS)),
                ],
                POS,
            ),
        ],
        POS,
    )

    assert check(quiz) == []
    ir = run(quiz, seed=42)
    rng = Random(42)
    assert [question.text for question in ir.questions] == [
        f"Draw {rng.randint(2, 9)}" for _ in range(5)
    ]
