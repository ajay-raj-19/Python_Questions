"""House Robber.

Problem Statement:
    Given an integer array `nums` representing the amount of money stored in
    each house along a street, return the maximum amount of money you can rob
    without robbing two adjacent houses.

Complexity:
    Time: O(n) where n is len(nums).
    Space: O(1) auxiliary space using two rolling DP state variables.
"""

from __future__ import annotations

import unittest


def rob(nums: list[int]) -> int:
    """Return the maximum non-adjacent sum in `nums`."""
    prev2 = 0
    prev1 = 0
    for amount in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + amount)
    return prev1


class TestHouseRobber(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(rob([1, 2, 3, 1]), 4)
        self.assertEqual(rob([2, 7, 9, 3, 1]), 12)
        self.assertEqual(rob([2, 1, 1, 2]), 4)

    def test_empty_single_and_zeros(self) -> None:
        self.assertEqual(rob([]), 0)
        self.assertEqual(rob([5]), 5)
        self.assertEqual(rob([0, 0, 0]), 0)


if __name__ == "__main__":
    unittest.main()
