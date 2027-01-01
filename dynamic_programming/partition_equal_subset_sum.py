"""Partition Equal Subset Sum.

Problem Statement:
    Given an integer array `nums` of positive integers, return True if you can
    partition the array into two subsets such that the sum of the elements in
    both subsets is equal, or False otherwise.

Complexity:
    Time: O(n * target) where n is len(nums) and target = sum(nums) // 2.
    Space: O(target) using a 1D boolean DP array.
"""

from __future__ import annotations

import unittest


def can_partition(nums: list[int]) -> bool:
    """Return True if `nums` can be partitioned into two equal-sum subsets."""
    if not nums:
        return True

    total = sum(nums)
    if total % 2 != 0:
        return False

    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True

    for num in nums:
        if num > target:
            return False
        for s in range(target, num - 1, -1):
            if dp[s - num]:
                dp[s] = True
        if dp[target]:
            return True

    return dp[target]


class TestCanPartition(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertTrue(can_partition([1, 5, 11, 5]))
        self.assertFalse(can_partition([1, 2, 3, 5]))
        self.assertTrue(can_partition([2, 2, 1, 1]))

    def test_edge_cases(self) -> None:
        self.assertTrue(can_partition([]))
        self.assertFalse(can_partition([7]))
        self.assertFalse(can_partition([1, 2, 5]))
        self.assertTrue(can_partition([100, 100]))


if __name__ == "__main__":
    unittest.main()
