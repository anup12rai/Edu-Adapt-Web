import datetime as dt
import unittest
from unittest.mock import patch
from backend.algorithms import adaptive_scheduler as scheduler


class PlannerTests(unittest.TestCase):
    def test_outstanding_batch_blocks_generation(self):
        today = dt.date.today().isoformat()
        with patch.object(scheduler, "tasks", return_value=[{"date": today, "done": 0}]):
            with self.assertRaises(ValueError):
                scheduler.plan(1, 60)

    def test_forecast_respects_daily_capacity(self):
        items = [{"id": 1, "name": "Topic", "subject": "OS", "remaining": 100}]
        with patch.object(scheduler, "workload", return_value=items):
            events = scheduler.forecast(1, 60, 7)
        self.assertEqual(sum(e["minutes"] for e in events), 100)
        self.assertEqual([e["minutes"] for e in events], [60, 40])
        self.assertNotEqual(events[0]["date"], events[1]["date"])
