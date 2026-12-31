import datetime as dt


def today():
    return dt.date.today()


def week_start():
    """Date of the latest Sunday. Weeks run from Sunday to Saturday."""
    day = today()
    return (day - dt.timedelta(days=(day.weekday() + 1) % 7)).isoformat()
