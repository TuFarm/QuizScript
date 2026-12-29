import json
from http.server import ThreadingHTTPServer
from threading import Thread
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import pytest

import quizscript_web
from quizscript.ast_nodes import Num, Option, Question, Quiz, Template
from quizscript.common import Pos, QuizSyntaxError

POS = Pos(1, 0)


@pytest.fixture
def web_url():
    with ThreadingHTTPServer(("127.0.0.1", 0), quizscript_web.PreviewHandler) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.05})
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}"
        finally:
            server.shutdown()
            thread.join()


def post_source(web_url: str, source: str, **extra) -> tuple[int, dict]:
    request = Request(
        web_url + "/generate",
        data=json.dumps({"source": source, **extra}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    try:
        response = urlopen(request, timeout=5)
    except HTTPError as error:
        response = error
    with response:
        return response.status, json.load(response)


def build_quiz(correct: bool) -> Quiz:
    question = Question(
        Template(["Đạo hàm của x^2"], POS),
        Num(2, POS),
        [Option(Template(["2x"], POS), correct, POS), Option(Template(["x"], POS), False, POS)],
        POS,
    )
    return Quiz("Calculus 1", [question], POS)


def test_editor_shows_source_and_preview(web_url):
    with urlopen(web_url, timeout=5) as response:
        page = response.read().decode("utf-8")

    assert '<textarea id="source"' in page
    assert "quiz &quot;Calculus 1 thực hành&quot;" in page
    assert '<iframe id="preview"' in page
    assert "Generate</button>" in page
    assert '<input id="code"' in page
    assert "Tải đề</button>" in page and "Tải đáp án</button>" in page


def test_generate_renders_html_from_source(web_url, monkeypatch):
    def parse_example(text):
        assert text == "quiz source"
        return build_quiz(correct=True)

    monkeypatch.setattr(quizscript_web, "parse", parse_example)
    status, payload = post_source(web_url, "quiz source")

    assert status == 200
    assert "<sup>2</sup>" in payload["html"]
    assert "Đáp án" not in payload["html"]
    assert payload["messages"] == []


def test_generate_reports_semantic_errors(web_url, monkeypatch):
    monkeypatch.setattr(quizscript_web, "parse", lambda _: build_quiz(correct=False))
    status, payload = post_source(web_url, "quiz source")

    assert status == 422
    assert any("E001" in message for message in payload["messages"])
    assert "html" not in payload


@pytest.mark.parametrize(
    ("error", "expected_status", "expected_message"),
    [
        (QuizSyntaxError("missing endline", POS), 422, "1:0 SYNTAX missing endline"),
        (NotImplementedError(), 503, "Parser QuizScript chưa sẵn sàng"),
    ],
)
def test_generate_reports_parser_errors(web_url, monkeypatch, error, expected_status, expected_message):
    def failing_parse(_):
        raise error

    monkeypatch.setattr(quizscript_web, "parse", failing_parse)
    status, payload = post_source(web_url, "quiz source")

    assert status == expected_status
    assert expected_message in payload["messages"][0]
    assert "html" not in payload


PARAM = quizscript_web.EXAMPLE.read_text(encoding="utf-8")


def test_same_code_gives_same_quiz_and_other_code_changes_it(web_url):
    first = post_source(web_url, PARAM, code="42")[1]
    again = post_source(web_url, PARAM, code="42")[1]
    other = post_source(web_url, PARAM, code="7")[1]

    assert first["code"] == 42
    assert first == again
    assert first["html"] != other["html"]


def test_empty_code_picks_a_new_code_that_can_be_replayed(web_url, monkeypatch):
    codes = iter([1111, 2222])
    monkeypatch.setattr(quizscript_web.random, "randint", lambda low, high: next(codes))
    assert quizscript_web.read_code("") == 1111
    assert quizscript_web.read_code(None) == 2222
    monkeypatch.undo()

    result = post_source(web_url, PARAM)[1]
    assert post_source(web_url, PARAM, code=str(result["code"]))[1] == result


def test_key_page_marks_answers_of_the_same_quiz(web_url):
    status, result = post_source(web_url, PARAM, code="42")

    assert status == 200
    assert "Đạo hàm của x<sup>3</sup>" in result["html"]
    assert "Đạo hàm của x<sup>3</sup>" in result["key_html"]
    assert "Đáp án" in result["key_html"] and "Đáp án" not in result["html"]


@pytest.mark.parametrize("code", ["abc", "-1", "1.5", "1234567890", True, ["1"]])
def test_invalid_code_is_rejected(web_url, code):
    status, result = post_source(web_url, PARAM, code=code)

    assert status == 400
    assert "Mã đề" in result["messages"][0]
