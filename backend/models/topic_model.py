def list_topics(db, uid):
    return db.all("SELECT t.id,t.unit_id,s.id AS subject_id,s.name AS subject,n.name AS unit,"
                  "t.name,t.minutes,t.weight,t.done FROM topics t JOIN units n ON n.id=t.unit_id "
                  "JOIN subjects s ON s.id=n.subject_id WHERE s.user_id=? ORDER BY t.id", (uid,),
                  ("id", "unit_id", "subject_id", "subject", "unit", "name", "minutes", "weight", "done"))
