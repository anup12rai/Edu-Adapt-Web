
"""Pure planning and analysis functions shared by dashboard and calendar."""

import datetime as dt

from backend.algorithms.workload_calculator import remaining_work
from backend.algorithms.risk_prediction import assess_risk
from backend.algorithms.recommendation_engine import recommend
from backend.algorithms.readiness_calculator import gpa_estimate


def numeric_score(value, default=3):
    """Convert priority or difficulty to a score between 1 and 5."""

    if isinstance(value, (int, float)):
        return max(1.0, min(5.0, float(value)))

    levels = {
        "very low": 1,
        "low": 2,
        "medium": 3,
        "high": 4,
        "very high": 5,
        "easy": 1,
        "hard": 5
    }

    return float(levels.get(str(value).strip().lower(), default))


def difficulty_score(value):
    return numeric_score(value, default=3)


def ranked_topics(subjects, topics, tasks, sessions, day):
    """
    Rank unfinished topics using priority and difficulty.

    Difficulty: 60%
    Priority:   40%

    Subject-level values are used when topic-level values
    are not available.
    """

    subjects_by_id = {
        subject["id"]: subject
        for subject in subjects
    }

    remaining = remaining_work(topics, tasks)

    week = (day - dt.timedelta(days=6)).isoformat()
    today_string = day.isoformat()

    result = []

    for topic in topics:

        topic_id = topic["id"]
        left = remaining[topic_id]

        if left <= 0:
            continue

        subject = subjects_by_id.get(topic["subject_id"])

        if subject is None:
            continue

        priority = numeric_score(
            topic.get("priority", subject.get("priority", 3))
        )

        difficulty = difficulty_score(
            topic.get(
                "difficulty",
                subject.get("difficulty", "medium")
            )
        )

        # Main ranking formula.
        score = (priority * 0.4) + (difficulty * 0.6)

        # Deadline urgency is used as a tie-breaker.
        deadline = subject.get("deadline")

        if deadline:
            deadline_days = (
                dt.date.fromisoformat(deadline) - day
            ).days
        else:
            deadline_days = 365

        # Recent study information.
        focus = sum(
            session["minutes"]
            for session in sessions
            if session["subject_id"] == subject["id"]
            and session["date"] >= week
        )

        recent = [
            task for task in tasks
            if task["subject_id"] == subject["id"]
            and week <= task["date"] <= today_string
        ]

        completion = (
            sum(bool(task["done"]) for task in recent) / len(recent)
            if recent else 1
        )

        # A small urgency bonus, capped to avoid overwhelming difficulty.
        if deadline_days < 0:
            urgency_bonus = 0.5
        elif deadline_days <= 3:
            urgency_bonus = 0.4
        elif deadline_days <= 7:
            urgency_bonus = 0.3
        elif deadline_days <= 14:
            urgency_bonus = 0.2
        elif deadline_days <= 30:
            urgency_bonus = 0.1
        else:
            urgency_bonus = 0

        final_score = score + urgency_bonus

        # Attach scheduling information without changing database records.
        item = dict(topic)

        item["_planner_priority"] = priority
        item["_planner_difficulty"] = difficulty
        item["_planner_score"] = final_score
        item["subject"] = subject["name"]
        item["subject_name"] = subject["name"]

        result.append({
            "topic": item,
            "remaining": left,
            "score": final_score,
            "focus": focus,
            "completion": completion
        })

    # Highest score first.
    result.sort(
        key=lambda item: (
            -item["score"],
            item["topic"]["id"]
        )
    )

    return [
        (item["topic"], item["remaining"])
        for item in result
    ]


def analyze(subjects, topics, tasks, sessions, day):
    """Calculate subject progress and study risk."""

    remaining = remaining_work(topics, tasks)

    result = []

    for subject in subjects:

        items = [
            topic for topic in topics
            if topic["subject_id"] == subject["id"]
        ]

        total = sum(
            topic["minutes"] for topic in items
        )

        left = sum(
            remaining[topic["id"]] for topic in items
        )

        completed = max(0, total - left)

        percent = (
            round(completed * 100 / total)
            if total > 0 else 0
        )

        days = (
            (
                dt.date.fromisoformat(subject["deadline"]) - day
            ).days
            if subject.get("deadline")
            else None
        )

        focus = sum(
            session["minutes"]
            for session in sessions
            if session["subject_id"] == subject["id"]
        )

        risk = assess_risk(
            left,
            days,
            subject["difficulty"],
            focus
        )

        message = recommend(risk, left)

        result.append({
            "subject_id": subject["id"],
            "name": subject["name"],
            "percent": percent,
            "completed": completed,
            "total": total,
            "remaining": left,
            "focus_minutes": focus,
            "risk": risk,
            "recommendation": message
        })

    return result
