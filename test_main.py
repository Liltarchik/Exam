import unittest
from main import progression_sum


class SumTest(unittest.TestCase):
    def test_values(self):
        self.assertEqual(progression_sum(0), 0)
        self.assertEqual(progression_sum(1), 2)
        self.assertEqual(progression_sum(3), 15)

    def test_negative(self):
        with self.assertRaises(ValueError):
            progression_sum(-1)