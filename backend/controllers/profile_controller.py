from backend.utils import text, number
from backend.models.user_model import update_profile, update_avatar
from backend.utils.avatar import avatar_value


def handle(action, data, user, db, auth, academic, token):
    uid = user["id"]
    if action == "profile":
        name = text(data.get("name"), "Name", 100)
        minutes = number(data.get("daily_minutes"), "Daily minutes", 15, 720)
        update_profile(db, uid, name, minutes)
    elif action == "avatar":
        avatar = avatar_value(data.get("avatar"))
        update_avatar(db, uid, avatar)
        return {"ok": True, "avatar": avatar}
    elif action == "logout":
        auth.logout(token)
    elif action == "delete_account":
        auth.delete(user, data.get("password"))
    elif action == "session":
        sid = academic.require("subject", data.get("subject_id"))
        minutes = number(data.get("minutes"), "Minutes", 1, 720)
        db.run("INSERT INTO sessions(user_id,subject_id,minutes) VALUES(?,?,?)", (uid, sid, minutes))
    elif action == "assessment":
        from backend.utils import ApiError
        sid = academic.require("subject", data.get("subject_id"))
        try:
            grade = float(data.get("grade"))
        except (TypeError, ValueError):
            raise ApiError("Enter a grade point between 0 and 4.")
        if not 0 <= grade <= 4:
            raise ApiError("Enter a grade point between 0 and 4.")
        db.run("INSERT INTO assessments(user_id,subject_id,grade) VALUES(?,?,?)", (uid, sid, grade))
    return {"ok": True}
