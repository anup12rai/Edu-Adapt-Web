"""Daily batches and non-binding calendar forecasts."""
import datetime as dt
from backend.database.query import sql, literal, rows
from backend.models.subject_model import subjects
from backend.models.topic_model import topics
from backend.models.task_model import tasks
from backend.algorithms.priority_algorithm import priority_score
from backend.algorithms.workload_calculator import remaining_minutes


def workload(uid):
    subs = {s["id"]: s for s in subjects(uid)}
    history = tasks(uid)
    logs = rows(f"FROM sessions WHERE user_id={uid}", {"subject_id": "subject_id", "minutes": "minutes",
                                                     "date": "DATE(studied_at)"})
    result = []
    today = dt.date.today()
    for topic in topics(uid):
        if topic["done"]:
            continue
        subject = subs[topic["subject_id"]]
        completed = sum(t["minutes"] for t in history if t["topic_id"] == topic["id"] and t["done"])
        remaining = remaining_minutes(topic["minutes"], completed)
        if not remaining:
            continue
        days = (dt.date.fromisoformat(subject["deadline"]) - today).days if subject["deadline"] else 365
        week_start = (today - dt.timedelta(days=6)).isoformat()
        focus = sum(log["minutes"] for log in logs if log["subject_id"] == subject["id"] and log["date"] >= week_start)
        recent = [t for t in history if t["subject_id"] == subject["id"] and week_start <= t["date"] <= today.isoformat()]
        rate = sum(bool(t["done"]) for t in recent) / len(recent) if recent else 1
        score = priority_score(subject, topic, days, focus, rate)
        result.append({**topic, "remaining": remaining, "score": score})
    return sorted(result, key=lambda t: (-t["score"], t["id"]))


def forecast(uid, daily, days=30, start=None, reserved=None):
    """Project work onto dates without changing stored tasks."""
    day = start or dt.date.today()
    end = dt.date.today() + dt.timedelta(days=days)
    capacity = daily
    output = []
    for topic in workload(uid):
        left = max(0, topic["remaining"] - (reserved or {}).get(topic["id"], 0))
        while left and day < end:
            if capacity == 0:
                day += dt.timedelta(days=1)
                capacity = daily
                continue
            amount = min(left, capacity, 60)
            output.append({"topic_id": topic["id"], "topic": topic["name"], "subject": topic["subject"],
                           "date": day.isoformat(), "minutes": amount, "done": 0, "projected": True})
            left -= amount
            capacity -= amount
    return output


def plan(uid, daily):
    """Generate one batch for today after all earlier batches are complete."""
    today = dt.date.today().isoformat()
    history = tasks(uid)
    if any(not t["done"] and t["date"] <= today for t in history):
        raise ValueError("Complete all outstanding tasks before generating another plan.")
    # Remove uncompleted future tasks created by the earlier scheduler.
    sql("DELETE a FROM tasks a JOIN topics t ON t.id=a.topic_id JOIN units n ON n.id=t.unit_id "
        f"JOIN subjects s ON s.id=n.subject_id WHERE s.user_id={uid} AND a.done=0 AND a.study_date>{literal(today)}")
    capacity = daily
    inserts = []
    for topic in workload(uid):
        left = topic["remaining"]
        while left and capacity:
            amount = min(left, capacity, 60)
            inserts.append(f"({topic['id']},{literal(today)},{amount},0)")
            left -= amount
            capacity -= amount
        if not capacity:
            break
    if not inserts:
        raise ValueError("All topics are complete. Add more topics to create a plan.")
    sql("INSERT INTO tasks(topic_id,study_date,minutes,done) VALUES" + ",".join(inserts))


def calendar_plan(uid, daily, days):
    today = dt.date.today()
    history = tasks(uid)
    actual = [t for t in history if t["date"] == today.isoformat()]
    # Forecast after stored tasks. Deduct their pending minutes from the projection.
    reserved = {}
    for task in history:
        if not task["done"] and task["date"] <= today.isoformat():
            reserved[task["topic_id"]] = reserved.get(task["topic_id"], 0) + task["minutes"]
    next_day = today + dt.timedelta(days=1) if actual or reserved else today
    return actual + forecast(uid, daily, days, next_day, reserved)
