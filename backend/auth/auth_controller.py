from backend.utils import ApiError


def handle(action, data, auth):
    if action == "register":
        return {"token": auth.register(data)}
    if action == "login":
        return {"token": auth.login(data)}
    raise ApiError("Unknown authentication action.", 404)
