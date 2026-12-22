"""Serve the QuizScript editor on the local machine."""

import json
from html import escape
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from quizscript.codegen_html import to_html
from quizscript.common import QuizRuntimeError, QuizSyntaxError
from quizscript.interpreter import run
from quizscript.parser import parse
from quizscript.semantic import check

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "web" / "index.html"
EXAMPLE = ROOT / "examples" / "01_basic.qz"


def generate_preview(source: str) -> tuple[HTTPStatus, dict]:
    try:
        quiz = parse(source)
    except NotImplementedError:
        return HTTPStatus.SERVICE_UNAVAILABLE, {
            "messages": ["Parser QuizScript chưa sẵn sàng. Bạn có thể soạn mã trước và thử lại sau khi nhóm ghép parser."]
        }
    except QuizSyntaxError as error:
        return HTTPStatus.UNPROCESSABLE_ENTITY, {
            "messages": [f"{error.pos.line}:{error.pos.col} SYNTAX {error.message}"]
        }

    diagnostics = check(quiz)
    messages = [
        f"{item.pos.line}:{item.pos.col} {item.level} {item.code} {item.message}"
        for item in diagnostics
    ]
    if any(item.level == "error" for item in diagnostics):
        return HTTPStatus.UNPROCESSABLE_ENTITY, {"messages": messages}

    try:
        ir = run(quiz)
    except QuizRuntimeError as error:
        messages.append(f"{error.pos.line}:{error.pos.col} RUNTIME {error.message}")
        return HTTPStatus.UNPROCESSABLE_ENTITY, {"messages": messages}

    return HTTPStatus.OK, {"html": to_html(ir, with_key=False), "messages": messages}


class PreviewHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path != "/":
            self.send_error(HTTPStatus.NOT_FOUND)
            return

        page = PAGE.read_text(encoding="utf-8")
        example = escape(EXAMPLE.read_text(encoding="utf-8").rstrip("\n"))
        page = page.replace("<!-- QUIZ_EXAMPLE -->", example, 1)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", page.encode("utf-8"))

    def do_POST(self) -> None:
        if self.path != "/generate":
            self.send_error(HTTPStatus.NOT_FOUND)
            return

        if self.headers.get_content_type() != "application/json":
            self._json(HTTPStatus.UNSUPPORTED_MEDIA_TYPE, {"messages": ["Yêu cầu cần có định dạng JSON."]})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0:
                raise ValueError("Missing request body")
            data = json.loads(self.rfile.read(length))
        except ValueError:
            self._json(HTTPStatus.BAD_REQUEST, {"messages": ["Dữ liệu gửi lên không hợp lệ."]})
            return

        source = data.get("source") if isinstance(data, dict) else None
        if not isinstance(source, str) or not source.strip():
            self._json(HTTPStatus.BAD_REQUEST, {"messages": ["Hãy nhập mã QuizScript trước khi tạo đề."]})
            return

        status, result = generate_preview(source)
        self._json(status, result)

    def _json(self, status: HTTPStatus, data: dict) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self._send(status, "application/json; charset=utf-8", body)

    def _send(self, status: HTTPStatus, content_type: str, body: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8000), PreviewHandler) as server:
        print("QuizScript UI: http://127.0.0.1:8000", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
