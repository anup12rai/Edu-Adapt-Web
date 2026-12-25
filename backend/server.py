from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from backend.config import ROOT
from backend.request_handler import respond


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT / "frontend"), **kwargs)

    def do_POST(self):
        if self.path != "/api.cgi":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_error(400)
            return
        if not 0 < length <= 65536:
            self.send_error(413)
            return
        status, headers, body = respond(self.rfile.read(length), self.headers.get("Cookie"))
        self.send_response(status)
        for key, value in headers:
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body)


def serve(port=8000):
    print(f"EduAdapt is available at http://127.0.0.1:{port}")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
