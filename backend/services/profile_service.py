from backend.database.query import rows, sql
from backend.auth.password_handler import verify


def delete_account(uid, password):
    records = rows(f"FROM users WHERE id={uid}", {"hash": "password_hash"})
    if not records or not verify(str(password), records[0]["hash"]):
        raise ValueError("Enter your current password to delete your account.")
    sql(f"DELETE FROM users WHERE id={uid}")
