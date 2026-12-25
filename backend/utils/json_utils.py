import json


def decode_request(body):
    payload = json.loads(body)
    if not isinstance(payload, dict) or not isinstance(payload.get("data", {}), dict):
        raise ValueError("Invalid request.")
    return payload
