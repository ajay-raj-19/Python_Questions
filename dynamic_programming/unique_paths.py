"""Unique Paths.

Problem Statement:
    There is a robot on an `m x n` grid initially at the top-left corner
    `(0, 0)` trying to reach the bottom-right corner `(m - 1, n - 1)`. The
    robot can only move either down or right at any step. Return the number of
    possible unique paths.

Complexity:
    Time: O(m * n) using a 1D rolling DP row.
    Space: O(min(m, n)) auxiliary space.
"""

from __future__ import annotations

import unittest


def unique_paths(m: int, n: int) -> int:
    """Return the number of down/right paths in an `m x n` grid."""
    if m <= 0 or n <= 0:
        return 0

    rows, cols = max(m, n), min(m, n)
    dp = [1] * cols

    for _ in range(1, rows):
        for c in range(1, cols):
            dp[c] += dp[c - 1]

    return dp[-1]


class TestUniquePaths(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(unique_paths(3, 7), 28)
        self.assertEqual(unique_paths(3, 2), 3)
        self.assertEqual(unique_paths(7, 3), 28)

    def test_boundaries(self) -> None:
        self.assertEqual(unique_paths(1, 5), 1)
        self.assertEqual(unique_paths(5, 1), 1)
        self.assertEqual(unique_paths(1, 1), 1)
        self.assertEqual(unique_paths(0, 4), 0)
        self.assertEqual(unique_paths(4, 0), 0)


if __name__ == "__main__":
    unittest.main()
