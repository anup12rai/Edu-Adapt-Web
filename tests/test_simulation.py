import unittest
from backend.algorithms.readiness_calculator import estimate


class SimulationTests(unittest.TestCase):
    def test_no_grades(self):
        self.assertFalse(estimate(3.8, [], 0.5)["available"])

    def test_target_changes_chance(self):
        grades = [{"grade": 3.7, "credits": 3}]
        self.assertGreater(estimate(3.0, grades, 1)["chance"], estimate(3.8, grades, 1)["chance"])
