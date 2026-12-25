from backend.database.query import rows


def list_units(uid):
    return rows("FROM units n JOIN subjects s ON s.id=n.subject_id "
                f"WHERE s.user_id={uid} ORDER BY n.id",
                {"id": "n.id", "subject_id": "s.id", "name": "n.name"})
