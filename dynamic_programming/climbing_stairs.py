"""Climbing Stairs.

Problem Statement:
    You are climbing a staircase that takes `n` steps to reach the top. Each
    time you can either climb `1` or `2` steps. Return the number of distinct
    ways you can climb to the top.

Complexity:
    Time: O(n) using iterative Fibonacci-style DP.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def climb_stairs(n: int) -> int:
    """Return the number of distinct 1-or-2-step ways to climb `n` stairs."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1

    prev2, prev1 = 1, 1
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev2 + prev1
    return prev1


class TestClimbStairs(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(climb_stairs(2), 2)
        self.assertEqual(climb_stairs(3), 3)
        self.assertEqual(climb_stairs(5), 8)
        self.assertEqual(climb_stairs(10), 89)

    def test_boundaries_and_invalid(self) -> None:
        self.assertEqual(climb_stairs(0), 1)
        self.assertEqual(climb_stairs(1), 1)
        with self.assertRaises(ValueError):
            climb_stairs(-1)


if __name__ == "__main__":
    unittest.main()
