from dataclasses import dataclass
from enum import Enum
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from spartan.network.contenttype import *

@dataclass
class Response:
    status: int
    body: str
    headers: dict[str, str]
    content_type: ContentType

@dataclass
class Request:
    method: str
    path: str
    headers: dict[str, str]
    body: str
    query: dict[str, list[str]]

def createhandler(middle, encoding):
    class BasicHandler(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):
            pass

        # def middle(self, request: Request) -> Response:
        #     return Response(200, "", {})

        def do_any(self, method: str):
            parsed_url = urlparse(self.path)
            query_params = parse_qs(parsed_url.query)

            body = None
            if method in ["POST", "PUT", "PATCH"]:
                body=self.rfile.read(int(self.headers["Content-Length"])).decode(encoding)

            result: Response = middle(Request(
                method=method,
                path=parsed_url.path,
                headers=dict(self.headers),
                body=body,
                query=query_params,
            ))

            if result.body is None:
                raise ValueError("Response body is None")
            if result.status is None:
                raise ValueError("Response status is None")

            self.send_response(result.status)
            for i in self.headers:
                self.send_header(i, self.headers[i])

            for key, val in result.headers.items():
                self.send_header(key, val)
            self.end_headers()
            self.wfile.write(result.body.encode(encoding))
            self.wfile.flush()

        def do_GET(self):
            self.do_any("GET")

        def do_POST(self):
            self.do_any("POST")

        def do_PUT(self):
            self.do_any("PUT")

        def do_PATCH(self):
            self.do_any("PATCH")

        def do_DELETE(self):
            self.do_any("DELETE")

        def do_HEAD(self):
            self.do_any("HEAD")

        def do_OPTIONS(self):
            self.do_any("OPTIONS")

        def do_CONNECT(self):
            self.do_any("CONNECT")

        def do_TRACE(self):
            self.do_any("TRACE")
    return BasicHandler