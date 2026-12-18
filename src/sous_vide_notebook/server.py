"""Local HTTP server: 127.0.0.1 only, stdlib only."""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import plan, DEMO
from .web import PAGE

PORT = 19940


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1994",
                             "porta": self.server.server_address[1]})
        elif self.path == "/api/demo":
            self._json(200, plan(DEMO))
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/bath":
            self._json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, plan(data))
        except Exception as exc:
            self._json(400, {"error": str(exc)})


def make_server(port=None):
    if port is None:
        port = int(os.environ.get("ARA_PORT", PORT))
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve():
    httpd = make_server()
    print(f"ara1994 http://127.0.0.1:{httpd.server_address[1]}", flush=True)
    httpd.serve_forever()
