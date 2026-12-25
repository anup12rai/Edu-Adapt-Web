from backend.algorithms.adaptive_scheduler import calendar_plan


def calendar_data(uid, daily, days):
    return calendar_plan(uid, daily, days)
