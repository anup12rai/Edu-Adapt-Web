import datetime as dt


def today():
    return dt.date.today()


def week_start():
    day = today()
    return (day - dt.timedelta(days=day.weekday())).isoformat()
