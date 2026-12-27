#!"C:/Python313/python.exe"
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from backend.request_handler import MAX_BODY, respond

try:
    size = int(os.environ.get("CONTENT_LENGTH", "0"))
except ValueError:
    size = 0
if os.environ.get("REQUEST_METHOD") != "POST" or not 0 < size <= MAX_BODY:
    status, headers, body = 400, [("Content-Type", "text/plain")], b"Invalid request."
else:
    status, headers, body = respond(sys.stdin.buffer.read(size), os.environ.get("HTTP_COOKIE", ""))
head = f"Status: {status}\r\n" + "".join(f"{key}: {value}\r\n" for key, value in headers) + "\r\n"
sys.stdout.buffer.write(head.encode("ascii") + body)
