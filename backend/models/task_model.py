def list_tasks(db, uid):
    return db.all("SELECT a.id,a.topic_id,s.id AS subject_id,s.name AS subject,t.name AS topic,"
                  "a.study_date AS date,a.minutes,a.done,a.completed_on FROM tasks a JOIN topics t ON t.id=a.topic_id "
                  "JOIN units n ON n.id=t.unit_id JOIN subjects s ON s.id=n.subject_id "
                  "WHERE s.user_id=? ORDER BY a.study_date,a.id", (uid,),
                  ("id", "topic_id", "subject_id", "subject", "topic", "date", "minutes", "done", "completed_on"))
