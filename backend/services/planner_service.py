
"""Planner service for Edu-Adapt."""

import datetime as dt

from backend.algorithms.planning import ranked_topics
from backend.algorithms.adaptive_scheduler import allocate
from backend.utils import ApiError, today, number


class PlannerService:

    def __init__(self, db, academic, daily):
        self.db = db
        self.data = academic
        self.daily = daily

    def ranked(self):
        """Return unfinished topics ranked by priority and difficulty."""

        return ranked_topics(
            self.data.subjects(),
            self.data.topics(),
            self.data.tasks(),
            self.data.sessions(),
            today()
        )

    def generate(self):
        """Generate today's adaptive study plan."""

        history = self.data.tasks()
        day = today().isoformat()

        if any(
            not task["done"] and task["date"] <= day
            for task in history
        ):
            raise ApiError(
                "Complete outstanding tasks before generating another plan."
            )

        ranked = self.ranked()

        if not ranked:
            raise ApiError(
                "All topics are complete. Add more topics to make another plan."
            )

        blocks = allocate(ranked, self.daily, today(), 1)

        if not blocks:
            raise ApiError("No study tasks could be generated.")

        from backend.database.query import bind

        values = [
            bind(
                "(?,?,?,0)",
                (
                    block["topic_id"],
                    block["date"],
                    block["minutes"]
                )
            )
            for block in blocks
        ]

        self.db.script(
            "START TRANSACTION; "
            "INSERT INTO tasks(topic_id,study_date,minutes,done) VALUES "
            + ",".join(values)
            + "; COMMIT;"
        )

    def complete_task(self, ident):
        """Complete a task and update its topic progress."""

        ident = self.data.require("task", ident)

        task = next(
            (
                item for item in self.data.tasks()
                if item["id"] == ident
            ),
            None
        )

        if task is None:
            raise ApiError("Task not found.")

        if task["done"]:
            return

        self.db.run(
            "UPDATE tasks SET done=1,completed_on=? WHERE id=? AND done=0",
            (today().isoformat(), ident)
        )

        # Reload data to calculate current completion.
        tasks = self.data.tasks()

        topic = next(
            (
                item for item in self.data.topics()
                if item["id"] == task["topic_id"]
            ),
            None
        )

        if topic is None:
            raise ApiError("Related topic not found.")

        completed_minutes = sum(
            item["minutes"]
            for item in tasks
            if (
                item["topic_id"] == topic["id"]
                and item["done"]
            )
        )

        self.db.run(
            "UPDATE topics SET done=? WHERE id=?",
            (
                1 if completed_minutes >= topic["minutes"] else 0,
                topic["id"]
            )
        )

    def toggle_topic(self, ident, done):
        """Manually mark a topic complete or incomplete."""

        ident = self.data.require("topic", ident)

        done = number(done, "Completion", 0, 1)

        self.db.run(
            "UPDATE topics SET done=? WHERE id=?",
            (done, ident)
        )

        if done:
            self.db.run(
                "UPDATE tasks SET done=1,completed_on=? WHERE topic_id=? AND done=0",
                (today().isoformat(), ident)
            )
        else:
            self.db.run(
                "DELETE FROM tasks WHERE topic_id=?",
                (ident,)
            )

    def calendar(self, days):
        """Generate a subject-wise adaptive calendar."""

        days = number(days, "Days", 1, 30)

        day = today()
        end = (
            day + dt.timedelta(days=days)
        ).isoformat()

        history = self.data.tasks()

        actual = [
            task for task in history
            if day.isoformat() <= task["date"] < end
        ]

        reserved = {}

        for task in history:
            if not task["done"]:
                topic_id = task["topic_id"]

                reserved[topic_id] = (
                    reserved.get(topic_id, 0)
                    + task["minutes"]
                )

        ranked = [
            (
                topic,
                max(
                    0,
                    remaining - reserved.get(topic["id"], 0)
                )
            )
            for topic, remaining in self.ranked()
        ]

        start = (
            day + dt.timedelta(days=1)
            if actual or reserved
            else day
        )

        projected = allocate(
            ranked,
            self.daily,
            start,
            days
        )

        return actual + [
            block for block in projected
            if block["date"] < end
        ]
