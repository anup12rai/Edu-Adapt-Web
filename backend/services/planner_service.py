import datetime as dt
from backend.algorithms.planning import ranked_topics
from backend.algorithms.adaptive_scheduler import allocate
from backend.utils import ApiError, today, number


class PlannerService:
    def __init__(self, db, academic, daily):
        self.db, self.data, self.daily = db, academic, daily

    def ranked(self):
        return ranked_topics(self.data.subjects(), self.data.topics(), self.data.tasks(), self.data.sessions(), today())

    def generate(self):
        history = self.data.tasks()
        day = today().isoformat()
        if any(not t["done"] and t["date"] <= day for t in history):
            raise ApiError("Complete outstanding tasks before generating another plan.")
        blocks = allocate(self.ranked(), self.daily, today(), 1)
        if not blocks:
            raise ApiError("All topics are complete. Add more topics to make another plan.")
        from backend.database.query import bind
        values = [bind("(?,?,?,0)", (b["topic_id"], b["date"], b["minutes"])) for b in blocks]
        self.db.script("START TRANSACTION; INSERT INTO tasks(topic_id,study_date,minutes,done) VALUES"
                       + ",".join(values) + "; COMMIT;")

    def complete_task(self, ident):
        ident = self.data.require("task", ident)
        task = next(t for t in self.data.tasks() if t["id"] == ident)
        self.db.run("UPDATE tasks SET done=1 WHERE id=?", (ident,))
        topic = next(t for t in self.data.topics() if t["id"] == task["topic_id"])
        completed = sum(t["minutes"] for t in self.data.tasks() if t["topic_id"] == topic["id"] and t["done"])
        if completed >= topic["minutes"]:
            self.db.run("UPDATE topics SET done=1 WHERE id=?", (topic["id"],))

    def toggle_topic(self, ident, done):
        ident = self.data.require("topic", ident)
        done = number(done, "Completion", 0, 1)
        self.db.run("UPDATE topics SET done=? WHERE id=?", (done, ident))
        if done:
            self.db.run("UPDATE tasks SET done=1 WHERE topic_id=?", (ident,))
        else:
            self.db.run("DELETE FROM tasks WHERE topic_id=?", (ident,))

    def calendar(self, days):
        days = number(days, "Days", 1, 30)
        day = today()
        end = (day + dt.timedelta(days=days)).isoformat()
        history = self.data.tasks()
        actual = [t for t in history if day.isoformat() <= t["date"] < end]
        reserved = {}
        for task in history:
            if not task["done"]:
                reserved[task["topic_id"]] = reserved.get(task["topic_id"], 0) + task["minutes"]
        ranked = [(t, max(0, left - reserved.get(t["id"], 0))) for t, left in self.ranked()]
        start = day + dt.timedelta(days=1) if actual or reserved else day
        return actual + [b for b in allocate(ranked, self.daily, start, days) if b["date"] < end]
