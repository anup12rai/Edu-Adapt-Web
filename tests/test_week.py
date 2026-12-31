import datetime as dt
import unittest
from unittest.mock import patch
from backend.utils import week_start


class WeekTests(unittest.TestCase):
    def test_week_runs_from_sunday_to_saturday(self):
        for day, start in (("2026-12-26", "2026-12-20"), ("2026-12-27", "2026-12-27"),
                           ("2026-12-28", "2026-12-27"), ("2027-01-02", "2026-12-27"), ("2027-01-03", "2027-01-03")):
            with patch("backend.utils.date_utils.today", return_value=dt.date.fromisoformat(day)):
                self.assertEqual(week_start(), start)


if __name__ == "__main__":
    unittest.main()
