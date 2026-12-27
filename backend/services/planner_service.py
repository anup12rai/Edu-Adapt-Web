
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

        # Prevent duplicate plans while earlier tasks are outstanding.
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

        blocks = allocate(
            ranked,
            self.daily,
            today(),
            1
        )

        if not blocks:
            raise ApiError(
                "No study tasks could be generated."
            )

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
        """Mark a task complete and update its topic if finished."""

        ident = self.data.require("task", ident)

        task = next(
            task for task in self.data.tasks()
            if task["id"] == ident
        )

        self.db.run(
            "UPDATE tasks SET done=1 WHERE id=?",
            (ident,)
        )

        topic = next(
            topic for topic in self.data.topics()
            if topic["id"] == task["topic_id"]
        )

        completed = sum(
            item["minutes"]
            for item in self.data.tasks()
            if (
                item["topic_id"] == topic["id"]
                and item["done"]
            )
        )

        if completed >= topic["minutes"]:
            self.db.run(
                "UPDATE topics SET done=1 WHERE id=?",
                (topic["id"],)
            )

    def toggle_topic(self, ident, done):
        """Manually mark a topic complete or incomplete."""

        ident = self.data.require("topic", ident)

        done = number(
            done,
            "Completion",
            0,
            1
        )

        self.db.run(
            "UPDATE topics SET done=? WHERE id=?",
            (done, ident)
        )

        if done:
            self.db.run(
                "UPDATE tasks SET done=1 WHERE topic_id=?",
                (ident,)
            )
        else:
            self.db.run(
                "DELETE FROM tasks WHERE topic_id=?",
                (ident,)
            )

    def calendar(self, days):
        """Generate a subject-wise adaptive calendar."""

        days = number(
            days,
            "Days",
            1,
            30
        )

        day = today()

        end = (
            day + dt.timedelta(days=days)
        ).isoformat()

        history = self.data.tasks()

        # Tasks already stored in the requested date range.
        actual = [
            task for task in history
            if (
                day.isoformat() <= task["date"] < end
            )
        ]

        # Reserve time for all unfinished tasks.
        reserved = {}

        for task in history:

            if not task["done"]:

                topic_id = task["topic_id"]

                reserved[topic_id] = (
                    reserved.get(topic_id, 0)
                    + task["minutes"]
                )

        # Exclude work that is already scheduled.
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

        # Start tomorrow if there are already tasks scheduled.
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

        # Return existing tasks and projected tasks.
        return actual + [
            block
            for block in projected
            if block["date"] < end
        ]
