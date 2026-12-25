from backend.models.subject_model import subjects
from backend.models.topic_model import topics
import datetime as dt


def upcoming_deadlines(uid):
    pending = {t["subject_id"] for t in topics(uid) if not t["done"]}
    today = dt.date.today()
    return [s for s in subjects(uid) if s["id"] in pending and s["deadline"] and
            (dt.date.fromisoformat(s["deadline"]) - today).days <= 7]
