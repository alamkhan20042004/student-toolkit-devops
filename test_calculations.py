import unittest
from calculations import gpa, percentage

class CalculationTests(unittest.TestCase):
    def test_weighted_gpa(self):
        self.assertAlmostEqual(gpa([3, 1], [4, 2]), 3.5)
    def test_attendance(self):
        self.assertEqual(percentage(24, 30), 80)
    def test_marks(self):
        self.assertEqual(percentage(85, 100), 85)
    def test_invalid_inputs(self):
        for a, t in [(2, 0), (11, 10), ('nan', 10), (-1, 10)]:
            with self.assertRaises(ValueError):
                percentage(a, t)
        with self.assertRaises(ValueError):
            gpa([3], [5])
