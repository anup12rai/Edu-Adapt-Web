import datetime as dt
import json
import unittest
from backend.algorithms.planning import allocate, remaining_work, analyze, gpa_estimate
from backend.auth.password_handler import hash_password, check_password
from backend.database.connection import bind
from backend.utils.pdf_document import make_pdf
from backend.request_handler import respond


class CoreTests(unittest.TestCase):
    def test_password(self):
        stored = hash_password("study password")
        self.assertTrue(check_password("study password", stored))
        self.assertFalse(check_password("wrong", stored))

    def test_binding(self):
        self.assertEqual(bind("SELECT ?,?", (None, "'hello'")), "SELECT NULL,CONVERT(X'2768656c6c6f27' USING utf8mb4)")

    def test_requests(self):
        status, _, body = respond(b'{"action":"dashboard","data":{}}')
        self.assertEqual(status, 401)
        self.assertIn("log in", json.loads(body)["error"])
        self.assertEqual(respond(b"not json")[0], 400)

    def test_planning(self):
        topic = {"id": 1, "subject": "OS", "name": "Processes", "minutes": 100, "done": 0}
        tasks = [{"topic_id": 1, "minutes": 20, "done": 1}]
        self.assertEqual(remaining_work([topic], tasks)[1], 80)
        blocks = allocate([(topic, 80)], 60, dt.date(2026, 7, 1), 7)
        self.assertEqual([b["minutes"] for b in blocks], [60, 20])
        self.assertNotEqual(blocks[0]["date"], blocks[1]["date"])

    def test_pdf_and_estimate(self):
        self.assertTrue(make_pdf(["Study plan (week)"]).startswith(b"%PDF-1.4"))
        self.assertFalse(gpa_estimate(3.8, [], 0.5)["available"])
        self.assertTrue(gpa_estimate(3.8, [{"grade": 3.5, "credits": 3}], .8)["available"])
