"""Contains Duplicate II.

Problem Statement:
    Given an integer array `nums` and an integer `k`, return True if there are
    two distinct indices `i` and `j` in the array such that `nums[i] == nums[j]`
    and `abs(i - j) <= k`.

Complexity:
    Time: O(n) where n is len(nums) using a bounded sliding window set.
    Space: O(min(n, k)) for the active window set.
"""

from __future__ import annotations

import unittest


def contains_nearby_duplicate(nums: list[int], k: int) -> bool:
    """Return True if equal elements exist within index distance `k`."""
    if k <= 0 or len(nums) < 2:
        return False

    window: set[int] = set()
    for idx, num in enumerate(nums):
        if num in window:
            return True
        window.add(num)
        if len(window) > k:
            window.remove(nums[idx - k])

    return False


class TestContainsNearbyDuplicate(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertTrue(contains_nearby_duplicate([1, 2, 3, 1], 3))
        self.assertTrue(contains_nearby_duplicate([1, 0, 1, 1], 1))
        self.assertFalse(contains_nearby_duplicate([1, 2, 3, 1, 2, 3], 2))

    def test_edge_cases(self) -> None:
        self.assertFalse(contains_nearby_duplicate([1, 1], 0))
        self.assertFalse(contains_nearby_duplicate([], 2))
        self.assertFalse(contains_nearby_duplicate([5], 1))
        self.assertTrue(contains_nearby_duplicate([-1, 4, -1], 2))


if __name__ == "__main__":
    unittest.main()
