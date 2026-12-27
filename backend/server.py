from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from backend.config import ROOT
from backend.request_handler import MAX_BODY, respond


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT / "frontend"), **kwargs)

    def do_POST(self):
        if self.path != "/api.cgi":
            self.send_error(404)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            size = 0
        if not 0 < size <= MAX_BODY:
            self.send_error(400)
            return
        status, headers, body = respond(self.rfile.read(size), self.headers.get("Cookie", ""))
        self.send_response(status)
        for name, value in headers:
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def serve(port=8000):
    with ThreadingHTTPServer(("127.0.0.1", port), Handler) as server:
        print(f"EduAdapt: http://127.0.0.1:{port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
