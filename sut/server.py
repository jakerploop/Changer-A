"""Servidor independiente de TecnoShop (opcional; el panel principal ya lo sirve en /sut/)."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sut import app


class Handler(BaseHTTPRequestHandler):
    def _handle(self, method):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length) if method == "POST" else b""
        status, headers, data = app.handle(self, method, self.path, body)
        self.send_response(status)
        if isinstance(headers, dict):
            for k, v in headers.items():
                self.send_header(k, v)
        else:
            self.send_header("Content-Type", headers)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        if data:
            self.wfile.write(data)

    def do_GET(self):
        self._handle("GET")

    def do_POST(self):
        self._handle("POST")

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    print(f"TecnoShop (SUT) en http://127.0.0.1:{port}/sut/")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
