from backend.database.query import sql, rows
from backend.utils.validation import integer


def subjects(uid):
    return rows(f"FROM subjects WHERE user_id={uid} ORDER BY id",
                {k: k for k in ("id", "name", "priority", "difficulty", "deadline", "credits", "course_code")})

def owned_subject(uid, sid):
    sid = integer(sid, 1, 2147483647)
    if not sql(f"SELECT id FROM subjects WHERE id={sid} AND user_id={uid}"):
        raise ValueError("Subject not found.")
    return sid
