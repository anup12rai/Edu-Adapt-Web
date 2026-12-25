import unittest
from backend.algorithms.workload_calculator import remaining_minutes
from backend.utils.pdf_document import make_pdf


class AnalyticsTests(unittest.TestCase):
    def test_remaining(self):
        self.assertEqual(remaining_minutes(60, 20), 40)
        self.assertEqual(remaining_minutes(60, 80), 0)

    def test_pdf(self):
        pdf = make_pdf(["EduAdapt", "Study (today)"])
        self.assertTrue(pdf.startswith(b"%PDF-1.4"))
        self.assertTrue(pdf.endswith(b"%%EOF\n"))
        self.assertIn(b"xref", pdf)
