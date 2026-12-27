import datetime as dt


def allocate(ranked, daily, start, days):
    """Place ranked work into blocks within the daily study budget."""
    result = []
    day, capacity = start, daily
    end = start + dt.timedelta(days=days)
    for topic, left in ranked:
        while left > 0 and day < end:
            if capacity == 0:
                day += dt.timedelta(days=1)
                capacity = daily
                continue
            amount = min(left, capacity, 60)
            result.append({"topic_id": topic["id"], "subject": topic["subject"], "topic": topic["name"],
                           "date": day.isoformat(), "minutes": amount, "done": 0, "projected": True})
            left -= amount
            capacity -= amount
    return result
