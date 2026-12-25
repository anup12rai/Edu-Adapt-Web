from backend.database.query import rows


def tasks(uid):
    return rows("FROM tasks a JOIN topics t ON t.id=a.topic_id JOIN units n ON n.id=t.unit_id "
                f"JOIN subjects s ON s.id=n.subject_id WHERE s.user_id={uid} ORDER BY a.study_date,a.id",
                {"id": "a.id", "topic_id": "t.id", "topic": "t.name", "subject": "s.name",
                 "subject_id": "s.id", "date": "a.study_date", "minutes": "a.minutes", "done": "a.done"})
