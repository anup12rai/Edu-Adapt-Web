def require_user(auth, token):
    return auth.current(token)
