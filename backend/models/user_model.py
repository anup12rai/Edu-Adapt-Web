from backend.database.query import sql, literal


def update_profile(uid, name, daily):
    sql(f"UPDATE users SET name={literal(name)},daily_minutes={daily} WHERE id={uid}")
