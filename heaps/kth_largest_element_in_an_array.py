"""Kth Largest Element in an Array.

Problem Statement:
    Given an integer array `nums` and an integer `k`, return the `k`-th largest
    element in the array (in sorted order, not the `k`-th distinct element).

Complexity:
    Time: O(n log k) where n is len(nums) using a min-heap of size `k`.
    Space: O(k) for the min-heap.
"""

from __future__ import annotations

import heapq
import unittest


def find_kth_largest(nums: list[int], k: int) -> int:
    """Return the `k`-th largest integer in `nums`."""
    if not nums or k < 1 or k > len(nums):
        raise ValueError("k must satisfy 1 <= k <= len(nums)")

    min_heap: list[int] = []
    for num in nums:
        if len(min_heap) < k:
            heapq.heappush(min_heap, num)
        elif num > min_heap[0]:
            heapq.heapreplace(min_heap, num)

    return min_heap[0]


class TestKthLargest(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(find_kth_largest([3, 2, 1, 5, 6, 4], 2), 5)
        self.assertEqual(find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)

    def test_extremes_and_negatives(self) -> None:
        self.assertEqual(find_kth_largest([-1, -5, 0, 3], 1), 3)
        self.assertEqual(find_kth_largest([-1, -5, 0, 3], 4), -5)
        self.assertEqual(find_kth_largest([7], 1), 7)

    def test_invalid_k_raises(self) -> None:
        with self.assertRaises(ValueError):
            find_kth_largest([], 1)
        with self.assertRaises(ValueError):
            find_kth_largest([1, 2], 0)
        with self.assertRaises(ValueError):
            find_kth_largest([1, 2], 3)


if __name__ == "__main__":
    unittest.main()
