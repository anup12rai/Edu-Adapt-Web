import datetime as dt


class ApiError(Exception):
    def __init__(self, message, status=400):
        super().__init__(message)
        self.status = status


def text(value, name, limit=120):
    value = str(value or "").strip()
    if not value or len(value) > limit:
        raise ApiError(f"{name} must contain 1–{limit} characters.")
    return value


def number(value, name, low, high):
    try:
        n = int(value)
    except (ValueError, TypeError, OverflowError):
        raise ApiError(f"Enter a valid {name}.")
    if not low <= n <= high:
        raise ApiError(f"{name} must be between {low} and {high}.")
    return n


def date_or_none(value):
    if not value:
        return None
    try:
        return dt.date.fromisoformat(str(value)).isoformat()
    except ValueError:
        raise ApiError("Enter a valid date.")
