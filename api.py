"""Loopback-only HTTP demonstration for structured support triage.

No external model, authentication, persistence or production deployment.
"""
import json
import os
from security import RateLimiter, authorized
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from workflow import suggest_route, demo_model

MAX_BODY = 8192
LIMITER = RateLimiter()

def route(method, path, body=b""):
    if method == "GET" and path == "/health":
        return 200, {"status": "ok", "mode": "synthetic"}
    if method != "POST" or path != "/v1/triage":
        return 404, {"error": "not_found"}
    if len(body) > MAX_BODY:
        return 413, {"error": "payload_too_large"}
    try:
        data = json.loads(body)
        if not isinstance(data, dict) or set(data) != {"message"}:
            raise ValueError("Expected message field")
        return 200, suggest_route(data["message"], demo_model)
    except (ValueError, TypeError, UnicodeError):
        return 400, {"error": "invalid_request"}


class Handler(BaseHTTPRequestHandler):
    def respond(self, status, payload):
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        self.respond(*route("GET", self.path))

    def do_POST(self):
        token = os.environ.get('DEMO_API_TOKEN')
        if token and not authorized(self.headers.get('Authorization'), token):
            self.respond(401, {'error': 'unauthorized'})
            return
        if not LIMITER.allow():
            self.respond(429, {'error': 'rate_limited'})
            return
        if self.headers.get("Transfer-Encoding"):
            self.respond(400, {"error": "unsupported_transfer_encoding"})
            return
        if self.headers.get_content_type() != "application/json":
            self.respond(415, {"error": "expected_json"})
            return
        try:
            size = int(self.headers.get("Content-Length", "-1"))
        except ValueError:
            size = -1
        if size < 0 or size > MAX_BODY:
            self.respond(413 if size > MAX_BODY else 400, {"error": "invalid_length"})
            return
        self.connection.settimeout(5)
        try:
            body = self.rfile.read(size)
        except TimeoutError:
            self.respond(408, {"error": "request_timeout"})
            return
        if len(body) != size:
            self.respond(400, {"error": "incomplete_body"})
            return
        self.respond(*route("POST", self.path, body))


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8080), Handler) as server:
        print("Local reference: http://127.0.0.1:8080")
        server.serve_forever()
