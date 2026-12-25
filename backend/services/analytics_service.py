import datetime as dt
from backend.database.query import rows
from backend.models.subject_model import subjects
from backend.models.topic_model import topics
from backend.models.task_model import tasks
from backend.services.risk_service import subject_risk
from backend.services.recommendation_service import study_recommendation
from backend.models.unit_model import list_units
from backend.models.session_model import session_history
from backend.services.notification_service import notifications
from backend.utils.date_utils import week_start

TODAY = dt.date.today


def dashboard(uid):
    ss, tt, aa = subjects(uid), topics(uid), tasks(uid)
    logs = session_history(uid)
    units = list_units(uid)
    analysis = []
    for s in ss:
        items = [t for t in tt if t["subject_id"] == s["id"]]
        total = sum(t["minutes"] for t in items)
        completed = sum(t["minutes"] for t in items if t["done"])
        pct = round(100 * completed / total) if total else 0
        days = (dt.date.fromisoformat(s["deadline"]) - TODAY()).days if s["deadline"] else None
        partial = sum(t["minutes"] for t in aa if t["subject_id"] == s["id"] and t["done"]
                      and not next((x["done"] for x in items if x["id"] == t["topic_id"]), False))
        completed = min(total, completed + partial)
        pct = round(100 * completed / total) if total else 0
        focus = sum(log["minutes"] for log in logs if log["subject_id"] == s["id"])
        risk = subject_risk(total - completed, days, s["difficulty"], focus)
        analysis.append({"subject_id": s["id"], "name": s["name"], "percent": pct,
                         "risk": risk, "remaining": total - completed,
                         "focus_minutes": focus, "recommendation": study_recommendation(risk, days, total - completed)})
    week = week_start().isoformat()
    reflections = rows(f"FROM reflections WHERE user_id={uid} ORDER BY week_start DESC",
                       {"week": "week_start", "note": "note"})
    return {"subjects": ss, "units": units, "topics": tt, "tasks": aa, "sessions": logs,
            "analysis": analysis, "reflections": reflections, "week": week, "today": TODAY().isoformat(),
            "notifications": notifications(uid)}
