import json


def json_body(payload):
    return json.dumps(payload, ensure_ascii=False, allow_nan=False).encode("utf-8")
