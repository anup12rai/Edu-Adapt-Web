import json
import sys
import traceback
from backend.router import dispatch
from backend.utils import ApiError
from backend.database.connection import DatabaseError
from backend.utils.json_utils import decode_request
from backend.middleware.session_middleware import read_session
from backend.response import json_body

MAX_BODY = 65536


def respond(body, cookie_header=""):
    headers = [("Content-Type", "application/json; charset=utf-8"), ("Cache-Control", "no-store")]
    try:
        payload = decode_request(body)
        token = read_session(cookie_header)
        action = payload.get("action")
        result = dispatch(action, payload.get("data", {}), token)
        if "token" in result:
            token = result.pop("token")
            headers.append(("Set-Cookie", f"eduadapt={token}; Path=/; HttpOnly; SameSite=Lax; Max-Age=604800"))
        if action in ("logout", "delete_account"):
            headers.append(("Set-Cookie", "eduadapt=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0"))
        status = 200
    except (json.JSONDecodeError, UnicodeDecodeError):
        status, result = 400, {"error": "Invalid JSON request."}
    except ApiError as exc:
        status, result = exc.status, {"error": str(exc)}
    except DatabaseError as exc:
        status, result = 503, {"error": str(exc) + " Start MySQL and run python run.py --init."}
    except Exception:
        traceback.print_exc(file=sys.stderr)
        status, result = 500, {"error": "An unexpected error occurred. Check the server console."}
    return status, headers, json_body(result)
