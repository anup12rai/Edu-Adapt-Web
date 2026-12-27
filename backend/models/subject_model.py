def list_subjects(db, uid):
    return db.all("SELECT id,name,priority,difficulty,deadline,credits,course_code FROM subjects WHERE user_id=? ORDER BY id",
                  (uid,), ("id", "name", "priority", "difficulty", "deadline", "credits", "course_code"))
