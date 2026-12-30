def update_profile(db, uid, name, daily):
    db.run("UPDATE users SET name=?,daily_minutes=? WHERE id=?", (name, daily, uid))


def update_avatar(db, uid, avatar):
    db.run("UPDATE users SET avatar=? WHERE id=?", (avatar, uid))
