from backend.database.query import sql, rows


def add_session(uid, sid, minutes):
    sql(f"INSERT INTO sessions(user_id,subject_id,minutes) VALUES({uid},{sid},{minutes})")


def session_history(uid):
    return rows(f"FROM sessions WHERE user_id={uid} ORDER BY studied_at DESC",
                {"id": "id", "subject_id": "subject_id", "minutes": "minutes", "date": "DATE(studied_at)"})
