"""Reverse Integer (32-bit Signed Overflow Check).

Problem Statement:
    Given a signed 32-bit integer `x`, return `x` with its digits reversed. If
    reversing `x` causes the value to go outside the signed 32-bit integer range
    `[-2^31, 2^31 - 1]`, return `0`.

Complexity:
    Time: O(log_10(|x|)) — processes one decimal digit per iteration.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def reverse_integer(x: int) -> int:
    """Reverse digits of 32-bit signed integer `x`, returning 0 on overflow."""
    int_min = -(1 << 31)
    int_max = (1 << 31) - 1

    sign = -1 if x < 0 else 1
    remaining = abs(x)
    reversed_val = 0

    while remaining > 0:
        remaining, digit = divmod(remaining, 10)
        if reversed_val > (int_max - digit) // 10:
            if sign == 1 or reversed_val * 10 + digit > -int_min:
                return 0
        reversed_val = reversed_val * 10 + digit

    result = sign * reversed_val
    return result if int_min <= result <= int_max else 0


class TestReverseInteger(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(reverse_integer(123), 321)
        self.assertEqual(reverse_integer(-123), -321)
        self.assertEqual(reverse_integer(120), 21)
        self.assertEqual(reverse_integer(0), 0)

    def test_overflow_and_32bit_boundaries(self) -> None:
        self.assertEqual(reverse_integer(1534236469), 0)
        self.assertEqual(reverse_integer(-1534236469), 0)
        self.assertEqual(reverse_integer(-2147483648), 0)
        self.assertEqual(reverse_integer(-2147483412), -2143847412)


if __name__ == "__main__":
    unittest.main()
