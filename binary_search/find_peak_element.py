"""Find Peak Element.

Problem Statement:
    A peak element is an element that is strictly greater than its neighbors.
    Given a 0-indexed integer array `nums` where adjacent elements are unequal
    and out-of-bounds values are `-infinity`, return the index of any peak
    element in `O(log n)` time.

Complexity:
    Time: O(log n) via binary search comparing `nums[mid]` vs `nums[mid + 1]`.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def find_peak_element(nums: list[int]) -> int:
    """Return the index of a local peak element in `nums`."""
    if not nums:
        raise ValueError("nums must contain at least one element")

    left, right = 0, len(nums) - 1
    while left < right:
        mid = left + (right - left) // 2
        if nums[mid] < nums[mid + 1]:
            left = mid + 1
        else:
            right = mid
    return left


class TestFindPeakElement(unittest.TestCase):
    def _assert_is_peak(self, nums: list[int], idx: int) -> None:
        self.assertTrue(0 <= idx < len(nums))
        if idx > 0:
            self.assertGreater(nums[idx], nums[idx - 1])
        if idx + 1 < len(nums):
            self.assertGreater(nums[idx], nums[idx + 1])

    def test_standard_cases(self) -> None:
        for arr in ([1, 2, 3, 1], [1, 2, 1, 3, 5, 6, 4], [10, 5, 2], [2, 5, 10]):
            self._assert_is_peak(arr, find_peak_element(arr))

    def test_single_and_empty(self) -> None:
        self.assertEqual(find_peak_element([42]), 0)
        with self.assertRaises(ValueError):
            find_peak_element([])


if __name__ == "__main__":
    unittest.main()
