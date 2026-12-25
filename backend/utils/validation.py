import datetime as dt


def integer(value, low, high):
    try:
        n = int(value)
    except (TypeError, ValueError):
        raise ValueError("Enter a valid number.")
    if not low <= n <= high:
        raise ValueError(f"Number must be between {low} and {high}.")
    return n

def label(value, limit=120):
    value = str(value or "").strip()
    if not value or len(value) > limit:
        raise ValueError(f"Enter text between 1 and {limit} characters.")
    return value

def date_value(value):
    if not value:
        return None
    return dt.date.fromisoformat(value).isoformat()
