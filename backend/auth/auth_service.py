import datetime as dt
from backend.utils.security import session_id
from backend.database.query import literal, sql, rows



def user_for(token):
    if not token or len(token) != 64:
        return None
    found = rows("FROM users u JOIN logins l ON l.user_id=u.id WHERE l.token=" +
                 literal(token) + " AND l.expires>NOW()", {"id": "u.id", "name": "u.name",
                 "email": "u.email", "daily_minutes": "u.daily_minutes"})
    return found[0] if found else None

def login_token(uid):
    token = session_id()
    sql(f"INSERT INTO logins(token,user_id,expires) VALUES({literal(token)},{uid},DATE_ADD(NOW(), INTERVAL 7 DAY))")
    return token
