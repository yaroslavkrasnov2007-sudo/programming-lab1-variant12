import unittest

from lab1 import expressions, payroll


class Lab1Tests(unittest.TestCase):
    def test_payroll(self):
        self.assertEqual(payroll(100000, 1.2, 22440), (130000, 22866, 152866))
        self.assertEqual(payroll(80000, 0.9, 22440), (80000, 15366, 95366))

    def test_domain(self):
        for value in (0, 16, -1):
            with self.assertRaises(ValueError):
                expressions(value)
