"""Subarray Sum Equals K.

Problem Statement:
    Given an integer array `nums` and an integer `k`, return the total number
    of contiguous subarrays whose sum equals `k`.

Complexity:
    Time: O(n) where n is the length of `nums` using prefix sum frequencies.
    Space: O(n) in the worst case for the prefix sum hash map.
"""

from __future__ import annotations

import unittest
from collections import defaultdict


def subarray_sum(nums: list[int], k: int) -> int:
    """Return the number of contiguous subarrays in `nums` that sum to `k`."""
    prefix_counts: dict[int, int] = defaultdict(int)
    prefix_counts[0] = 1
    current_sum = 0
    total_subarrays = 0

    for num in nums:
        current_sum += num
        total_subarrays += prefix_counts[current_sum - k]
        prefix_counts[current_sum] += 1

    return total_subarrays


class TestSubarraySum(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(subarray_sum([1, 1, 1], 2), 2)
        self.assertEqual(subarray_sum([1, 2, 3], 3), 2)

    def test_negative_numbers_and_zeros(self) -> None:
        self.assertEqual(subarray_sum([1, -1, 0], 0), 3)
        self.assertEqual(subarray_sum([0, 0, 0], 0), 6)
        self.assertEqual(subarray_sum([-1, -1, 1], 0), 1)

    def test_single_element(self) -> None:
        self.assertEqual(subarray_sum([5], 5), 1)
        self.assertEqual(subarray_sum([5], 0), 0)

    def test_empty_input(self) -> None:
        self.assertEqual(subarray_sum([], 0), 0)
        self.assertEqual(subarray_sum([], 3), 0)


if __name__ == "__main__":
    unittest.main()
