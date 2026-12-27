import hashlib
import hmac
import secrets


def hash_password(password, salt=None):
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt), 600000)
    return salt + ":" + digest.hex()


def check_password(password, stored):
    try:
        return hmac.compare_digest(hash_password(password, stored.split(":")[0]), stored)
    except (ValueError, TypeError, AttributeError):
        return False
