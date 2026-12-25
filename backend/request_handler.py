from backend.router import handle
from backend.response import json_response
from backend.utils.json_utils import decode_request
from backend.middleware.session_middleware import session_token
from backend.middleware.error_handler import error_response


def respond(body, cookie_header):
    try:
        payload = decode_request(body)
        token = session_token(cookie_header)
        action = payload.get("action")
        result = handle(action, payload.get("data", {}), token)
        headers = []
        if "token" in result:
            token = result.pop("token")
            headers.append(("Set-Cookie", f"eduadapt={token}; Path=/; HttpOnly; SameSite=Lax; Max-Age=604800"))
        if action in ("logout", "delete_account"):
            headers.append(("Set-Cookie", "eduadapt=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0"))
        return json_response(200, result, headers)
    except Exception as exc:
        return error_response(exc)
