"""Pure planning and analysis functions shared by the dashboard and calendar."""
import datetime as dt
from backend.algorithms.priority_algorithm import priority_score
from backend.algorithms.workload_calculator import remaining_work
from backend.algorithms.risk_prediction import assess_risk
from backend.algorithms.recommendation_engine import recommend
from backend.algorithms.readiness_calculator import gpa_estimate
from backend.algorithms.adaptive_scheduler import allocate


def ranked_topics(subjects, topics, tasks, sessions, day):
    subs = {s["id"]: s for s in subjects}
    remaining = remaining_work(topics, tasks)
    week = (day - dt.timedelta(days=6)).isoformat()
    def score(topic):
        subject = subs[topic["subject_id"]]
        days = (dt.date.fromisoformat(subject["deadline"]) - day).days if subject["deadline"] else 365
        focus = sum(s["minutes"] for s in sessions if s["subject_id"] == subject["id"] and s["date"] >= week)
        recent = [t for t in tasks if t["subject_id"] == subject["id"] and week <= t["date"] <= day.isoformat()]
        completion = sum(bool(t["done"]) for t in recent) / len(recent) if recent else 1
        return priority_score(subject, topic, days, focus, completion)
    ranked = sorted((t for t in topics if remaining[t["id"]] > 0), key=lambda t: (-score(t), t["id"]))
    return [(t, remaining[t["id"]]) for t in ranked]


def analyze(subjects, topics, tasks, sessions, day):
    remaining = remaining_work(topics, tasks)
    result = []
    for subject in subjects:
        items = [t for t in topics if t["subject_id"] == subject["id"]]
        total = sum(t["minutes"] for t in items)
        left = sum(remaining[t["id"]] for t in items)
        days = (dt.date.fromisoformat(subject["deadline"]) - day).days if subject["deadline"] else None
        focus = sum(s["minutes"] for s in sessions if s["subject_id"] == subject["id"])
        risk = assess_risk(left, days, subject["difficulty"], focus)
        message = recommend(risk, left)
        result.append({"subject_id": subject["id"], "name": subject["name"], "percent": round(100 * (total-left) / total) if total else 0,
                       "remaining": left, "focus_minutes": focus, "risk": risk, "recommendation": message})
    return result


