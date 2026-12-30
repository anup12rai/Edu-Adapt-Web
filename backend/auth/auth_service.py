from backend.utils.security import session_token
from backend.auth.password_handler import hash_password, check_password
from backend.utils import ApiError, text


class AuthService:
    def __init__(self, db):
        self.db = db

    def register(self, data):
        name = text(data.get("name"), "Name", 100)
        email = text(data.get("email"), "Email", 190).lower()
        password = str(data.get("password") or "")
        if "@" not in email or not 8 <= len(password) <= 128:
            raise ApiError("Enter a valid email and a password of 8–128 characters.")
        if self.db.one("SELECT id FROM users WHERE email=?", (email,), ("id",)):
            raise ApiError("This email is already registered.")
        uid = self.db.insert("INSERT INTO users(name,email,password_hash) VALUES(?,?,?)",
                             (name, email, hash_password(password)))
        return self.start_session(uid)

    def login(self, data):
        email = str(data.get("email") or "").strip().lower()
        password = str(data.get("password") or "")
        if not email or not password or len(password) > 128:
            raise ApiError("Enter your email and password.")
        user = self.db.one("SELECT id,password_hash FROM users WHERE email=?", (email,), ("id", "password_hash"))
        if not user or not check_password(password, user["password_hash"]):
            raise ApiError("Email or password is incorrect.", 401)
        return self.start_session(user["id"])

    def start_session(self, uid):
        token = session_token()
        self.db.run("INSERT INTO logins(token,user_id,expires) VALUES(?,?,DATE_ADD(NOW(), INTERVAL 7 DAY))",
                    (token, uid))
        return token

    def current(self, token):
        if len(token) != 64:
            raise ApiError("Please log in.", 401)
        user = self.db.one("SELECT u.id,u.name,u.email,u.daily_minutes,u.avatar FROM users u "
                           "JOIN logins l ON l.user_id=u.id WHERE l.token=? AND l.expires>NOW()",
                           (token,), ("id", "name", "email", "daily_minutes", "avatar"))
        if not user:
            raise ApiError("Your session has expired. Please log in.", 401)
        return user

    def logout(self, token):
        if token:
            self.db.run("DELETE FROM logins WHERE token=?", (token,))

    def delete(self, user, password):
        record = self.db.one("SELECT password_hash FROM users WHERE id=?", (user["id"],), ("password_hash",))
        if not record or not check_password(str(password or ""), record["password_hash"]):
            raise ApiError("Enter your current password to delete the account.")
        self.db.run("DELETE FROM users WHERE id=?", (user["id"],))
