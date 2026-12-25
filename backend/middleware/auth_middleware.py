from backend.auth.auth_service import user_for


def require_user(token):
    user = user_for(token)
    if not user:
        raise PermissionError("Please log in.")
    return user
