"""Factorial Trailing Zeroes.

Problem Statement:
    Given a non-negative integer `n`, return the number of trailing zeroes in
    `n!` in `O(log n)` time.

Complexity:
    Time: O(log_5 n) by counting factors of 5 across powers of 5.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def trailing_zeroes(n: int) -> int:
    """Return the count of trailing zeroes in `n!`."""
    if n < 0:
        raise ValueError("n must be non-negative")

    count = 0
    divisor = 5
    while divisor <= n:
        count += n // divisor
        divisor *= 5
    return count


class TestTrailingZeroes(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(trailing_zeroes(0), 0)
        self.assertEqual(trailing_zeroes(3), 0)
        self.assertEqual(trailing_zeroes(5), 1)
        self.assertEqual(trailing_zeroes(25), 6)
        self.assertEqual(trailing_zeroes(100), 24)
        self.assertEqual(trailing_zeroes(1000), 249)

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            trailing_zeroes(-1)


if __name__ == "__main__":
    unittest.main()
