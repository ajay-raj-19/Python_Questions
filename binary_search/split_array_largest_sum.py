"""Split Array Largest Sum.

Problem Statement:
    Given an integer array `nums` of non-negative integers and an integer `k`,
    split `nums` into `k` non-empty contiguous subarrays such that the largest
    sum among these subarrays is minimized. Return that minimized largest sum.

Complexity:
    Time: O(n log(sum(nums))) via binary search on the maximum subarray sum.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def split_array(nums: list[int], k: int) -> int:
    """Return the minimized largest subarray sum when splitting into `k` parts."""
    if not nums or k < 1 or k > len(nums):
        raise ValueError("must satisfy 1 <= k <= len(nums)")

    def can_split(max_sum: int) -> bool:
        subarrays = 1
        current = 0
        for num in nums:
            if current + num > max_sum:
                subarrays += 1
                current = num
            else:
                current += num
        return subarrays <= k

    left = max(nums)
    right = sum(nums)

    while left < right:
        mid = left + (right - left) // 2
        if can_split(mid):
            right = mid
        else:
            left = mid + 1

    return left


class TestSplitArray(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(split_array([7, 2, 5, 10, 8], 2), 18)
        self.assertEqual(split_array([1, 2, 3, 4, 5], 2), 9)
        self.assertEqual(split_array([1, 4, 4], 3), 4)

    def test_boundaries_and_invalid(self) -> None:
        self.assertEqual(split_array([10, 20, 30], 1), 60)
        self.assertEqual(split_array([0, 0, 0], 2), 0)
        with self.assertRaises(ValueError):
            split_array([], 1)
        with self.assertRaises(ValueError):
            split_array([1, 2], 3)


if __name__ == "__main__":
    unittest.main()
