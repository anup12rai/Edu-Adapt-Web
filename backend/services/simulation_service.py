from backend.database.query import rows
from backend.models.subject_model import subjects
from backend.models.topic_model import topics
from backend.algorithms.readiness_calculator import estimate


def simulate(uid, minutes, days, target):
    if not 0 <= target <= 4:
        raise ValueError("Target GPA must be between 0 and 4.")
    subs = {s["id"]: s for s in subjects(uid)}
    items = topics(uid)
    total = sum(t["minutes"] for t in items)
    done = sum(t["minutes"] for t in items if t["done"])
    remaining = total - done
    grades = rows(f"FROM assessments WHERE user_id={uid} ORDER BY id", {"subject_id": "subject_id", "grade": "grade"})
    latest = {g["subject_id"]: g["grade"] for g in grades}
    weighted = [{"grade": grade, "credits": subs[sid]["credits"] or 1}
                for sid, grade in latest.items() if sid in subs]
    coverage = min(1, (done + minutes * days) / total) if total else 0
    return {"coverage": round(coverage * 100), "remaining": remaining, "capacity": minutes * days,
            **estimate(target, weighted, coverage)}
