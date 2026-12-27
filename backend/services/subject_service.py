import json
from backend.config import ROOT
from backend.database.query import bind
from backend.database.transaction import transaction
from backend.utils import ApiError, text, number, date_or_none


class SubjectService:
    def __init__(self, db, academic):
        self.db, self.data = db, academic

    def subject(self, data, editing=False):
        name = text(data.get("name"), "Subject name")
        priority = number(data.get("priority", 3), "Priority", 1, 5)
        difficulty = number(data.get("difficulty", 3), "Difficulty", 1, 5)
        credits = number(data["credits"], "Credit hours", 1, 30) if data.get("credits") else None
        deadline = date_or_none(data.get("deadline"))
        if editing:
            sid = self.data.require("subject", data.get("id"))
            self.db.run("UPDATE subjects SET name=?,priority=?,difficulty=?,credits=?,deadline=? WHERE id=?",
                        (name, priority, difficulty, credits, deadline, sid))
        else:
            self.db.run("INSERT INTO subjects(user_id,name,priority,difficulty,credits,deadline) VALUES(?,?,?,?,?,?)",
                        (self.data.uid, name, priority, difficulty, credits, deadline))

    def unit(self, data, editing=False):
        name = text(data.get("name"), "Unit name")
        if editing:
            uid = self.data.require("unit", data.get("id"))
            self.db.run("UPDATE units SET name=? WHERE id=?", (name, uid))
        else:
            sid = self.data.require("subject", data.get("subject_id"))
            self.db.run("INSERT INTO units(subject_id,name) VALUES(?,?)", (sid, name))

    def topic(self, data, editing=False):
        name = text(data.get("name"), "Topic name", 160)
        minutes = number(data.get("minutes", 30), "Minutes", 5, 600)
        weight = number(data.get("weight", 3), "Weight", 1, 5)
        if editing:
            tid = self.data.require("topic", data.get("id"))
            self.db.run("UPDATE topics SET name=?,minutes=?,weight=? WHERE id=?", (name, minutes, weight, tid))
        else:
            uid = self.data.require("unit", data.get("unit_id"))
            self.db.run("INSERT INTO topics(unit_id,name,minutes,weight) VALUES(?,?,?,?)", (uid, name, minutes, weight))

    def delete(self, kind, ident):
        tables = {"subject": "subjects", "unit": "units", "topic": "topics"}
        if kind not in tables:
            raise ApiError("Unknown item.")
        ident = self.data.require(kind, ident)
        self.db.run(f"DELETE FROM {tables[kind]} WHERE id=?", (ident,))

    def import_semester(self):
        catalog = json.loads((ROOT / "database/catalog.json").read_text(encoding="utf-8-sig"))
        existing = {s["course_code"] for s in self.data.subjects()}
        commands = []
        for course in catalog:
            if course["code"] in existing:
                continue
            commands.append(bind("INSERT INTO subjects(user_id,name,credits,course_code) VALUES(?,?,?,?)",
                                 (self.data.uid, course["title"], course["credits"], course["code"])))
            commands.append("SET @sid=LAST_INSERT_ID()")
            for unit, hours, topics in course["units"]:
                commands.append(bind("INSERT INTO units(subject_id,name) VALUES(@sid,?)", (unit,)))
                commands.append("SET @nid=LAST_INSERT_ID()")
                values = [bind("(@nid,?,30,3)", (name,)) for name in topics.split("|")]
                commands.append("INSERT INTO topics(unit_id,name,minutes,weight) VALUES" + ",".join(values))
        transaction(self.db, commands)
