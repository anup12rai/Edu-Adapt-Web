from backend.response import json_response


def error_response(exc):
    if isinstance(exc, PermissionError):
        return json_response(401, {"error": str(exc)})
    if isinstance(exc, (ValueError, TypeError, KeyError)):
        return json_response(400, {"error": str(exc) or "Invalid request."})
    return json_response(500, {"error": "Database operation failed. Check the server configuration."})
