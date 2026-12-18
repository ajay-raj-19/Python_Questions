"""Pow(x, n) (Binary Exponentiation).

Problem Statement:
    Implement `my_pow(x, n)`, which calculates `x` raised to the integer
    power `n` (i.e., `x^n`) without relying on built-in exponentiation.

Complexity:
    Time: O(log |n|) where n is the exponent.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def my_pow(x: float, n: int) -> float:
    """Return `x` raised to the integer power `n` using iterative squaring."""
    if n == 0:
        return 1.0
    if x == 0.0 and n < 0:
        raise ZeroDivisionError("0.0 cannot be raised to a negative power")

    exp = n
    base = float(x)
    if exp < 0:
        base = 1.0 / base
        exp = -exp

    result = 1.0
    while exp > 0:
        if exp & 1:
            result *= base
        base *= base
        exp >>= 1
    return result


class TestMyPow(unittest.TestCase):
    def test_positive_exponents(self) -> None:
        self.assertAlmostEqual(my_pow(2.0, 10), 1024.0)
        self.assertAlmostEqual(my_pow(2.1, 3), 9.261)
        self.assertAlmostEqual(my_pow(3.0, 1), 3.0)

    def test_negative_exponents(self) -> None:
        self.assertAlmostEqual(my_pow(2.0, -2), 0.25)
        self.assertAlmostEqual(my_pow(4.0, -3), 1.0 / 64.0)

    def test_zero_exponent_and_base(self) -> None:
        self.assertEqual(my_pow(2.0, 0), 1.0)
        self.assertEqual(my_pow(0.0, 0), 1.0)
        self.assertEqual(my_pow(-5.0, 0), 1.0)
        self.assertEqual(my_pow(0.0, 5), 0.0)

    def test_negative_base(self) -> None:
        self.assertAlmostEqual(my_pow(-2.0, 3), -8.0)
        self.assertAlmostEqual(my_pow(-2.0, 4), 16.0)
        self.assertAlmostEqual(my_pow(-2.0, -3), -0.125)

    def test_unit_base_and_large_exponent(self) -> None:
        self.assertEqual(my_pow(1.0, 10**9), 1.0)
        self.assertEqual(my_pow(-1.0, 10**9), 1.0)
        self.assertEqual(my_pow(-1.0, 10**9 + 1), -1.0)

    def test_zero_to_negative_power_raises(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            my_pow(0.0, -1)


if __name__ == "__main__":
    unittest.main()
