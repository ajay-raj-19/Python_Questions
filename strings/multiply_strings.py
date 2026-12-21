"""Multiply Strings.

Problem Statement:
    Given two non-negative integers `num1` and `num2` represented as decimal
    strings, return their product as a decimal string without converting the
    entire inputs to built-in integer types. Raises ValueError for empty or
    non-digit inputs.

Complexity:
    Time: O(m * n) where m and n are the lengths of `num1` and `num2`.
    Space: O(m + n) for the intermediate digit array and resulting string.
"""

from __future__ import annotations

import unittest


def multiply(num1: str, num2: str) -> str:
    """Multiply two non-negative decimal integer strings and return the product string."""
    if not num1 or not num2:
        raise ValueError("Input strings must be non-empty.")
    if not (num1.isascii() and num1.isdigit() and num2.isascii() and num2.isdigit()):
        raise ValueError("Input strings must contain only ASCII digits.")

    if num1 == "0" or num2 == "0":
        return "0"

    m, n = len(num1), len(num2)
    digits = [0] * (m + n)

    for i in range(m - 1, -1, -1):
        d1 = ord(num1[i]) - ord("0")
        for j in range(n - 1, -1, -1):
            d2 = ord(num2[j]) - ord("0")
            pos_low = i + j + 1
            pos_high = i + j
            total = d1 * d2 + digits[pos_low]
            digits[pos_low] = total % 10
            digits[pos_high] += total // 10

    first_nonzero = 0
    while first_nonzero < len(digits) - 1 and digits[first_nonzero] == 0:
        first_nonzero += 1

    return "".join(str(d) for d in digits[first_nonzero:])


class TestMultiplyStrings(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(multiply("2", "3"), "6")
        self.assertEqual(multiply("123", "456"), "56088")
        self.assertEqual(multiply("999", "999"), "998001")

    def test_zero_and_identity(self) -> None:
        self.assertEqual(multiply("0", "0"), "0")
        self.assertEqual(multiply("0", "123456"), "0")
        self.assertEqual(multiply("1", "98765"), "98765")

    def test_large_numbers(self) -> None:
        a = "12345678901234567890"
        b = "98765432109876543210"
        self.assertEqual(multiply(a, b), str(int(a) * int(b)))

    def test_leading_zeros(self) -> None:
        self.assertEqual(multiply("000", "005"), "0")
        self.assertEqual(multiply("0012", "034"), "408")

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            multiply("", "5")
        with self.assertRaises(ValueError):
            multiply("-3", "4")
        with self.assertRaises(ValueError):
            multiply("12a", "3")


if __name__ == "__main__":
    unittest.main()
