from backend.models.subject_model import list_subjects
from backend.models.unit_model import list_units
from backend.models.topic_model import list_topics
from backend.models.task_model import list_tasks
from backend.models.session_model import list_sessions, list_grades
from backend.utils import ApiError, number


class AcademicData:
    def __init__(self, db, uid):
        self.db, self.uid = db, uid

    def subjects(self):
        return list_subjects(self.db, self.uid)

    def units(self):
        return list_units(self.db, self.uid)

    def topics(self):
        return list_topics(self.db, self.uid)

    def tasks(self):
        return list_tasks(self.db, self.uid)

    def sessions(self):
        return list_sessions(self.db, self.uid)

    def reflections(self):
        return self.db.all("SELECT week_start AS week,note FROM reflections WHERE user_id=? ORDER BY week_start DESC",
                           (self.uid,), ("week", "note"))

    def grades(self):
        return list_grades(self.db, self.uid)

    def require(self, kind, value):
        ident = number(value, "ID", 1, 2147483647)
        collections = {"subject": self.subjects, "unit": self.units, "topic": self.topics, "task": self.tasks}
        if kind not in collections or not any(row["id"] == ident for row in collections[kind]()):
            raise ApiError(f"{kind.title()} not found.", 404)
        return ident
