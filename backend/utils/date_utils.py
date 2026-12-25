import datetime as dt


def week_start(day=None):
    day = day or dt.date.today()
    return day - dt.timedelta(days=day.weekday())
