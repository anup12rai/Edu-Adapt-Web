#!"C:/Python313/python.exe"
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from backend.request_handler import respond

try:
    length = int(os.environ.get("CONTENT_LENGTH", "0") or "0")
except ValueError:
    length = 0
if os.environ.get("REQUEST_METHOD") != "POST" or not 0 < length <= 65536:
    sys.stdout.buffer.write(b"Status: 400 Bad Request\r\nContent-Type: text/plain\r\n\r\nInvalid request.")
else:
    status, headers, body = respond(sys.stdin.buffer.read(length), os.environ.get("HTTP_COOKIE"))
    head = f"Status: {status}\r\n" + "".join(f"{k}: {v}\r\n" for k, v in headers) + "\r\n"
    sys.stdout.buffer.write(head.encode("ascii") + body)
