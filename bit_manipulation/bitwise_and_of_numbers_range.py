"""Bitwise AND of Numbers Range.

Problem Statement:
    Given two integers `left` and `right` (`0 <= left <= right`), return the
    bitwise AND of all integers in the inclusive range `[left, right]`.

Complexity:
    Time: O(log(right)) — shifts both bounds right until their common bit prefix.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def range_bitwise_and(left: int, right: int) -> int:
    """Return the bitwise AND of all integers in `[left, right]`."""
    if left < 0 or right < left:
        raise ValueError("must satisfy 0 <= left <= right")

    shift = 0
    while left < right:
        left >>= 1
        right >>= 1
        shift += 1
    return left << shift


class TestRangeBitwiseAnd(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(range_bitwise_and(5, 7), 4)
        self.assertEqual(range_bitwise_and(0, 0), 0)
        self.assertEqual(range_bitwise_and(1, 2147483647), 0)

    def test_equal_and_power_of_two_boundaries(self) -> None:
        self.assertEqual(range_bitwise_and(12, 12), 12)
        self.assertEqual(range_bitwise_and(12, 15), 12)
        self.assertEqual(range_bitwise_and(7, 8), 0)

    def test_invalid_range_raises(self) -> None:
        with self.assertRaises(ValueError):
            range_bitwise_and(-1, 5)
        with self.assertRaises(ValueError):
            range_bitwise_and(10, 5)


if __name__ == "__main__":
    unittest.main()
