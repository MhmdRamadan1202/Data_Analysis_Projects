import unittest

from calculator.evaluator import evaluate, InvalidExpressionError


class TestEvaluator(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(evaluate("2 + 2"), 4)

    def test_precedence(self):
        self.assertEqual(evaluate("2 + 3 * 4"), 14)

    def test_parentheses(self):
        self.assertEqual(evaluate("2 * (3 + 4)"), 14)

    def test_division_float(self):
        self.assertEqual(evaluate("7 / 2"), 3.5)

    def test_floor_division(self):
        self.assertEqual(evaluate("7 // 2"), 3)

    def test_modulo(self):
        self.assertEqual(evaluate("7 % 3"), 1)

    def test_power(self):
        self.assertEqual(evaluate("2 ** 3"), 8)

    def test_unary(self):
        self.assertEqual(evaluate("-3 + +5"), 2)

    def test_invalid_name(self):
        with self.assertRaises(InvalidExpressionError):
            evaluate("a + 1")

    def test_function_call_blocked(self):
        with self.assertRaises(InvalidExpressionError):
            evaluate("__import__('os').system('ls')")

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate("1 / 0")

    def test_invalid_syntax(self):
        with self.assertRaises(InvalidExpressionError):
            evaluate("(2 + 3")


if __name__ == "__main__":
    unittest.main()