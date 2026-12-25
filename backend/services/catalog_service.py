import json
from backend.database.query import literal, rows
from backend.database.transaction import transaction


def import_semester(uid):
    catalog = [json.loads(row["payload"]) for row in rows("FROM syllabus_catalog ORDER BY code", {"payload": "payload"})]
    if not catalog:
        raise ValueError("The semester catalog is empty. Run python run.py --init.")
    existing = {r["code"] for r in rows(f"FROM subjects WHERE user_id={uid}", {"code": "course_code"})}
    statements = []
    for course in catalog:
        if course["code"] in existing:
            continue
        code = literal(course["code"])
        statements.append(f"INSERT INTO subjects(user_id,name,credits,course_code) VALUES({uid},"
                          f"{literal(course['title'])},{course['credits']},{code})")
        statements.append("SET @sid=LAST_INSERT_ID()")
        for unit, hours, contents in course["units"]:
            name = literal(unit)
            statements.append(f"INSERT INTO units(subject_id,name) VALUES(@sid,{name})")
            statements.append("SET @nid=LAST_INSERT_ID()")
            for topic in contents.split("|"):
                title = literal(topic)
                statements.append(f"INSERT INTO topics(unit_id,name,minutes) VALUES(@nid,{title},30)")
    if statements:
        transaction(statements)
