"""Sum of Two Integers (Bitwise Addition).

Problem Statement:
    Given two integers `a` and `b`, return the sum of the two integers without
    using the `+` or `-` operators.

Complexity:
    Time: O(1) — at most 32 iterations for 32-bit signed integer arithmetic.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def get_sum(a: int, b: int) -> int:
    """Return `a + b` using bitwise XOR and carry without `+` or `-`."""
    mask = 0xFFFFFFFF
    max_int = 0x7FFFFFFF

    while b != 0:
        carry = ((a & b) << 1) & mask
        a = (a ^ b) & mask
        b = carry

    return a if a <= max_int else ~(a ^ mask)


class TestGetSum(unittest.TestCase):
    def test_positive_integers(self) -> None:
        self.assertEqual(get_sum(1, 2), 3)
        self.assertEqual(get_sum(15, 27), 42)

    def test_negative_and_mixed_integers(self) -> None:
        self.assertEqual(get_sum(-2, 3), 1)
        self.assertEqual(get_sum(-5, -7), -12)
        self.assertEqual(get_sum(10, -10), 0)

    def test_zero_identity(self) -> None:
        self.assertEqual(get_sum(0, 0), 0)
        self.assertEqual(get_sum(0, -9), -9)
        self.assertEqual(get_sum(9, 0), 9)


if __name__ == "__main__":
    unittest.main()
