from backend.database.query import rows


def topics(uid):
    return rows("FROM topics t JOIN units n ON n.id=t.unit_id JOIN subjects s ON s.id=n.subject_id "
                f"WHERE s.user_id={uid} ORDER BY s.id,n.id,t.id",
                {"id": "t.id", "name": "t.name", "unit_id": "n.id", "unit": "n.name",
                 "subject_id": "s.id", "subject": "s.name", "minutes": "t.minutes",
                 "weight": "t.weight", "done": "t.done"})
