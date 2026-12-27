def update_profile(db, uid, name, daily):
    db.run("UPDATE users SET name=?,daily_minutes=? WHERE id=?", (name, daily, uid))
