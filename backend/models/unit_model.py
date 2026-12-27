def list_units(db, uid):
    return db.all("SELECT n.id,n.subject_id,n.name FROM units n JOIN subjects s ON s.id=n.subject_id "
                  "WHERE s.user_id=? ORDER BY n.id", (uid,), ("id", "subject_id", "name"))
