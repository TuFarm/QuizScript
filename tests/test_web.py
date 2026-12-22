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


def post_source(web_url: str, source: str) -> tuple[int, dict]:
    request = Request(
        web_url + "/generate",
        data=json.dumps({"source": source}).encode("utf-8"),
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
    assert "quiz &quot;Calculus 1&quot;" in page
    assert '<iframe id="preview"' in page
    assert "Generate</button>" in page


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
