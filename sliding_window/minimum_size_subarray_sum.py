"""Minimum Size Subarray Sum.

Problem Statement:
    Given an array of positive integers `nums` and a positive integer `target`,
    return the minimal length of a contiguous subarray of which the sum is
    greater than or equal to `target`. Return `0` if no such subarray exists.

Complexity:
    Time: O(n) where n is len(nums) using a two-pointer sliding window.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def min_subarray_len(target: int, nums: list[int]) -> int:
    """Return the minimum length of a subarray with sum >= `target`, or 0."""
    if target <= 0:
        raise ValueError("target must be positive")
    if not nums:
        return 0

    left = 0
    window_sum = 0
    best = len(nums) + 1

    for right, value in enumerate(nums):
        if value <= 0:
            raise ValueError("all elements in nums must be positive")
        window_sum += value
        while window_sum >= target:
            best = min(best, right - left + 1)
            window_sum -= nums[left]
            left += 1

    return 0 if best > len(nums) else best


class TestMinSubarrayLen(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(min_subarray_len(7, [2, 3, 1, 2, 4, 3]), 2)
        self.assertEqual(min_subarray_len(4, [1, 4, 4]), 1)
        self.assertEqual(min_subarray_len(11, [1, 1, 1, 1, 1, 1, 1, 1]), 0)

    def test_boundaries_and_invalid(self) -> None:
        self.assertEqual(min_subarray_len(5, []), 0)
        self.assertEqual(min_subarray_len(15, [1, 2, 3, 4, 5]), 5)
        with self.assertRaises(ValueError):
            min_subarray_len(0, [1, 2])
        with self.assertRaises(ValueError):
            min_subarray_len(3, [1, 0, 2])


if __name__ == "__main__":
    unittest.main()
