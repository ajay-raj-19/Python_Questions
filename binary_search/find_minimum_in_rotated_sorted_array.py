"""Find Minimum in Rotated Sorted Array.

Problem Statement:
    Given a sorted array of unique elements `nums` that has been rotated
    between 1 and n times, return the minimum element in O(log n) time.

Complexity:
    Time: O(log n) via binary search on the rotated array.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def find_min(nums: list[int]) -> int:
    """Return the minimum element in a rotated sorted array of unique integers."""
    if not nums:
        raise ValueError("nums must contain at least one element")

    left, right = 0, len(nums) - 1
    while left < right:
        mid = left + (right - left) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    return nums[left]


class TestFindMin(unittest.TestCase):
    def test_rotated_arrays(self) -> None:
        self.assertEqual(find_min([3, 4, 5, 1, 2]), 1)
        self.assertEqual(find_min([4, 5, 6, 7, 0, 1, 2]), 0)
        self.assertEqual(find_min([2, 1]), 1)

    def test_unrotated_and_single_element(self) -> None:
        self.assertEqual(find_min([11, 13, 15, 17]), 11)
        self.assertEqual(find_min([42]), 42)
        self.assertEqual(find_min([-5, -2, 0, 3, -9]), -9)

    def test_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            find_min([])


if __name__ == "__main__":
    unittest.main()
