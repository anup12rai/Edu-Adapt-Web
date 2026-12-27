def list_sessions(db, uid):
    return db.all("SELECT id,subject_id,minutes,DATE(studied_at) AS date FROM sessions "
                  "WHERE user_id=? ORDER BY studied_at DESC", (uid,), ("id", "subject_id", "minutes", "date"))


def list_grades(db, uid):
    return db.all("SELECT subject_id,grade FROM assessments WHERE user_id=? ORDER BY id",
                  (uid,), ("subject_id", "grade"))
