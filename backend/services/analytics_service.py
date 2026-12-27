import datetime as dt
from backend.algorithms.planning import analyze
from backend.utils import today
from backend.services.notification_service import notifications


def dashboard(user, data):
    subjects, topics, tasks, sessions = data.subjects(), data.topics(), data.tasks(), data.sessions()
    analysis = analyze(subjects, topics, tasks, sessions, today())
    return {"user": user, "subjects": subjects, "units": data.units(), "topics": topics, "tasks": tasks,
            "sessions": sessions, "analysis": analysis, "notifications": notifications(subjects, analysis),
            "reflections": data.reflections(), "today": today().isoformat(),
            "week": (today() - dt.timedelta(days=today().weekday())).isoformat()}


