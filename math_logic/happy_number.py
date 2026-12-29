"""Happy Number.

Problem Statement:
    Determine whether a positive integer `n` is a happy number: repeatedly
    replace `n` by the sum of the squares of its decimal digits until it either
    reaches `1` (happy) or enters an endless cycle not containing `1`.

Complexity:
    Time: O(log n) per step, converging in O(log n) steps.
    Space: O(1) auxiliary space using Floyd's cycle detection.
"""

from __future__ import annotations

import unittest


def is_happy(n: int) -> bool:
    """Return True if positive integer `n` eventually reaches 1."""
    if n <= 0:
        return False

    def next_num(val: int) -> int:
        total = 0
        while val > 0:
            val, digit = divmod(val, 10)
            total += digit * digit
        return total

    slow = n
    fast = next_num(n)
    while fast != 1 and slow != fast:
        slow = next_num(slow)
        fast = next_num(next_num(fast))

    return fast == 1


class TestHappyNumber(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertTrue(is_happy(19))
        self.assertTrue(is_happy(1))
        self.assertTrue(is_happy(7))
        self.assertFalse(is_happy(2))
        self.assertFalse(is_happy(4))

    def test_non_positive_inputs(self) -> None:
        self.assertFalse(is_happy(0))
        self.assertFalse(is_happy(-19))


if __name__ == "__main__":
    unittest.main()
