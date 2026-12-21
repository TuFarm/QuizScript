# Guards the shared contract (common.py, ast_nodes.py, function signatures).
# If this test fails after an AI-generated change, the change broke the contract: fix the code, not the test.
import inspect
from dataclasses import fields

import pytest

from quizscript import ast_nodes, codegen_html, common, interpreter, parser, semantic


def field_names(cls) -> list[str]:
    return [f.name for f in fields(cls)]


@pytest.mark.parametrize("cls, expected", [
    (common.Pos, ["line", "col"]),
    (common.Diagnostic, ["level", "code", "message", "pos"]),
    (common.QuestionIR, ["number", "text", "points", "options", "correct_index"]),
    (common.QuizIR, ["title", "questions"]),
    (ast_nodes.Num, ["value", "pos"]),
    (ast_nodes.Var, ["name", "pos"]),
    (ast_nodes.BinOp, ["op", "left", "right", "pos"]),
    (ast_nodes.Call, ["name", "args", "pos"]),
    (ast_nodes.Template, ["parts", "pos"]),
    (ast_nodes.Let, ["name", "expr", "pos"]),
    (ast_nodes.Option, ["text", "correct", "pos"]),
    (ast_nodes.Question, ["text", "points", "options", "pos"]),
    (ast_nodes.Repeat, ["count", "body", "pos"]),
    (ast_nodes.Quiz, ["title", "body", "pos"]),
], ids=lambda x: x.__name__ if isinstance(x, type) else "")
def test_dataclass_fields(cls, expected):
    assert field_names(cls) == expected


@pytest.mark.parametrize("func, params", [
    (parser.parse, ["text"]),
    (semantic.check, ["quiz"]),
    (interpreter.run, ["quiz", "seed"]),
    (codegen_html.to_html, ["ir", "with_key"]),
], ids=lambda x: x.__qualname__ if callable(x) else "")
def test_function_signatures(func, params):
    assert list(inspect.signature(func).parameters) == params


def test_defaults():
    assert inspect.signature(interpreter.run).parameters["seed"].default is None
    assert inspect.signature(codegen_html.to_html).parameters["with_key"].default is False


AST_CLASSES = [ast_nodes.Num, ast_nodes.Var, ast_nodes.BinOp, ast_nodes.Call, ast_nodes.Template,
               ast_nodes.Let, ast_nodes.Option, ast_nodes.Question, ast_nodes.Repeat, ast_nodes.Quiz]


class RecordingVisitor:
    """Answers any visitXxx call with the method name, so we can check accept() dispatch."""
    def __getattr__(self, name):
        return lambda node, param: (name, param)


@pytest.mark.parametrize("cls", AST_CLASSES, ids=lambda c: c.__name__)
def test_accept_calls_visit_classname(cls):
    # Lab convention (ASTUtils.py): node.accept(v, param) -> v.visit<ClassName>(node, param)
    node = cls(*[None] * len(fields(cls)))
    assert node.accept(RecordingVisitor(), "p") == ("visit" + cls.__name__, "p")


@pytest.mark.parametrize("exc", [common.QuizSyntaxError, common.QuizRuntimeError])
def test_errors_carry_message_and_pos(exc):
    e = exc("boom", common.Pos(3, 7))
    assert e.message == "boom" and e.pos == common.Pos(3, 7)
