import json


def json_response(status, payload, extra=()):
    headers = [("Content-Type", "application/json; charset=utf-8"), ("Cache-Control", "no-store"), *extra]
    return status, headers, json.dumps(payload, ensure_ascii=False).encode("utf-8")
