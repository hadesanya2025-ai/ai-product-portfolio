"""The local web page. It listens on this computer only and loads nothing from the internet."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .store import LedgerError

PAGE = Path(__file__).with_name("page.html")
MAX_BODY = 100_000


def make_server(ledger, port=8780):
    class Handler(BaseHTTPRequestHandler):
        server_version = "AutonomyLedger"

        def log_message(self, *args):
            pass

        def send(self, body, status=200, kind="application/json"):
            data = body.encode() if isinstance(body, str) else json.dumps(body).encode()
            self.send_response(status)
            self.send_header("Content-Type", f"{kind}; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'unsafe-inline'; "
                             "script-src 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(data)

        def local(self):
            """Refuse other sites that try to reach the page through the person's browser."""
            port = self.server.server_address[1]
            hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}
            origin = self.headers.get("Origin")
            if self.headers.get("Host") in hosts and (origin is None or origin in {f"http://{h}" for h in hosts}):
                return True
            self.send({"error": "Open this page from the computer it runs on."}, 403)
            return False

        def do_GET(self):
            if not self.local():
                return
            if self.path == "/":
                self.send(PAGE.read_text(encoding="utf-8"), kind="text/html")
            elif self.path == "/api/state":
                self.send(ledger.state())
            elif self.path == "/api/next":
                self.send({"case": ledger.next_case()})
            else:
                self.send({"error": "Not found"}, 404)

        def do_POST(self):
            if not self.local():
                return
            try:
                size = int(self.headers.get("Content-Length") or 0)
                if not 0 < size <= MAX_BODY or "application/json" not in self.headers.get("Content-Type", ""):
                    raise LedgerError("The request was not understood.")
                body = json.loads(self.rfile.read(size))
                if not isinstance(body, dict) or not all(isinstance(v, str) for v in body.values()):
                    raise LedgerError("The request was not understood.")
                if self.path == "/api/review":
                    ledger.review(body.get("id", ""), body.get("verdict", ""), body.get("reason", ""))
                    self.send({"ok": True})
                elif self.path == "/api/decide":
                    event = ledger.decide(body.get("kind", ""), body.get("level", ""), body.get("name", ""),
                                          body.get("reason", ""), body.get("review_on", ""))
                    self.send({"number": event["number"]})
                else:
                    self.send({"error": "Not found"}, 404)
            except LedgerError as e:
                self.send({"error": str(e)}, 400)
            except ValueError:
                self.send({"error": "The request was not understood."}, 400)

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)
