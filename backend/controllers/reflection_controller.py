import datetime as dt
from backend.utils import text, today


def handle(data, user, db):
    week = (today() - dt.timedelta(days=today().weekday())).isoformat()
    note = text(data.get("note"), "Reflection", 5000)
    db.run("INSERT INTO reflections(user_id,week_start,note) VALUES(?,?,?) "
           "ON DUPLICATE KEY UPDATE note=VALUES(note)", (user["id"], week, note))
    return {"ok": True}
