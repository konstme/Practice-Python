import unittest

from calculator import add_numbers, divide


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add_numbers(2, -3), -1)
        self.assertAlmostEqual(add_numbers(0.1, 0.2), 0.3)

    def test_divide(self):
        self.assertEqual(divide(5, 2), 2.5)
        self.assertEqual(divide(0, 7), 0)

    def test_zero_divisor(self):
        with self.assertRaises(ValueError):
            divide(1, 0)
