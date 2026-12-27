from backend.algorithms.workload_calculator import remaining_work
from backend.algorithms.readiness_calculator import gpa_estimate
from backend.utils import number, ApiError


def simulate(data, request):
    minutes = number(request.get("minutes"), "Daily minutes", 15, 720)
    days = number(request.get("days"), "Days", 1, 365)
    try:
        target = float(request.get("gpa", 0))
    except (TypeError, ValueError):
        raise ApiError("Enter a valid GPA.")
    if not 0 <= target <= 4:
        raise ApiError("GPA must be between 0 and 4.")
    topics, tasks = data.topics(), data.tasks()
    total = sum(t["minutes"] for t in topics)
    left = sum(remaining_work(topics, tasks).values())
    subjects = {s["id"]: s for s in data.subjects()}
    latest = {g["subject_id"]: g["grade"] for g in data.grades()}
    grades = [{"grade": grade, "credits": subjects[sid]["credits"] or 1} for sid, grade in latest.items() if sid in subjects]
    coverage = min(1, (total-left + minutes*days) / total) if total else 0
    return {"coverage": round(coverage*100), "remaining": left, "capacity": minutes*days, **gpa_estimate(target, grades, coverage)}
