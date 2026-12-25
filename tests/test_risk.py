import unittest
from backend.algorithms.risk_prediction import assess_risk
from backend.algorithms.recommendation_engine import recommend


class RiskTests(unittest.TestCase):
    def test_deadline_risk(self):
        self.assertEqual(assess_risk(120, 3, 3, 0), "High")
        self.assertEqual(assess_risk(0, 3, 3, 0), "Low")
        self.assertIn("focus", recommend("High", 3, 120))
