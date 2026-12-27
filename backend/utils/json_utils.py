import json
from backend.utils.validation import ApiError


def decode_request(body):
    payload = json.loads(body)
    if not isinstance(payload, dict):
        raise ApiError("Invalid request.")
    return payload
