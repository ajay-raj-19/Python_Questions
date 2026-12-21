"""Median of Two Sorted Arrays.

Problem Statement:
    Given two sorted arrays `nums1` and `nums2` of sizes m and n respectively,
    return the median of the two sorted arrays. The overall run time complexity
    should be O(log(min(m, n))). Raises ValueError if both arrays are empty.

Complexity:
    Time: O(log(min(m, n))) via binary search on the smaller array's partition.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import math
import unittest


def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    """Return the median of two sorted integer lists."""
    if not nums1 and not nums2:
        raise ValueError("At least one input array must be non-empty.")

    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    m, n = len(nums1), len(nums2)
    half = (m + n + 1) // 2
    low, high = 0, m

    while low <= high:
        i = (low + high) // 2
        j = half - i

        left1 = nums1[i - 1] if i > 0 else -math.inf
        right1 = nums1[i] if i < m else math.inf
        left2 = nums2[j - 1] if j > 0 else -math.inf
        right2 = nums2[j] if j < n else math.inf

        if left1 <= right2 and left2 <= right1:
            if (m + n) % 2 == 1:
                return float(max(left1, left2))
            return (max(left1, left2) + min(right1, right2)) / 2.0

        if left1 > right2:
            high = i - 1
        else:
            low = i + 1

    raise ValueError("Input arrays must be sorted in non-decreasing order.")


class TestFindMedianSortedArrays(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(find_median_sorted_arrays([1, 3], [2]), 2.0)
        self.assertEqual(find_median_sorted_arrays([1, 2], [3, 4]), 2.5)
        self.assertEqual(find_median_sorted_arrays([1, 3, 8], [7, 9, 10, 11]), 8.0)

    def test_one_empty_array(self) -> None:
        self.assertEqual(find_median_sorted_arrays([], [1]), 1.0)
        self.assertEqual(find_median_sorted_arrays([2, 4], []), 3.0)
        self.assertEqual(find_median_sorted_arrays([], [1, 2, 3, 4, 5]), 3.0)

    def test_both_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            find_median_sorted_arrays([], [])

    def test_single_elements_and_negatives(self) -> None:
        self.assertEqual(find_median_sorted_arrays([-5], [-10]), -7.5)
        self.assertEqual(find_median_sorted_arrays([-5, -3, -1], [-2, 0, 2]), -1.5)

    def test_duplicates_and_disjoint_ranges(self) -> None:
        self.assertEqual(find_median_sorted_arrays([2, 2, 2], [2, 2]), 2.0)
        self.assertEqual(find_median_sorted_arrays([100, 101], [1, 2, 3]), 3.0)
        self.assertEqual(find_median_sorted_arrays([1, 2, 3], [100, 101, 102]), 51.5)


if __name__ == "__main__":
    unittest.main()
