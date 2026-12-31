from backend.utils import text, week_start


def handle(data, user, db):
    note = text(data.get("note"), "Reflection", 5000)
    db.run("INSERT INTO reflections(user_id,week_start,note) VALUES(?,?,?) "
           "ON DUPLICATE KEY UPDATE note=VALUES(note)", (user["id"], week_start(), note))
    return {"ok": True}
