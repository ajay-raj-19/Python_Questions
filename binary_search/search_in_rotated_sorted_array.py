"""Search in Rotated Sorted Array.

Problem Statement:
    Given a strictly increasing integer array `nums` rotated at an unknown
    pivot index and an integer `target`, return the index of `target` if it is
    in `nums`, or -1 if it is not present. Must run in O(log n) time.

Complexity:
    Time: O(log n) where n is the length of `nums`.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def search_rotated(nums: list[int], target: int) -> int:
    """Return the index of target in a rotated sorted array, or -1 if absent."""
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid

        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1


class TestSearchRotated(unittest.TestCase):
    def test_rotated_found(self) -> None:
        self.assertEqual(search_rotated([4, 5, 6, 7, 0, 1, 2], 0), 4)
        self.assertEqual(search_rotated([4, 5, 6, 7, 0, 1, 2], 4), 0)
        self.assertEqual(search_rotated([4, 5, 6, 7, 0, 1, 2], 2), 6)

    def test_rotated_not_found(self) -> None:
        self.assertEqual(search_rotated([4, 5, 6, 7, 0, 1, 2], 3), -1)

    def test_unrotated_array(self) -> None:
        self.assertEqual(search_rotated([1, 3, 5, 7, 9], 7), 3)
        self.assertEqual(search_rotated([1, 3, 5, 7, 9], 2), -1)

    def test_negative_values(self) -> None:
        self.assertEqual(search_rotated([-2, 0, 3, -9, -5, -3], -5), 4)

    def test_empty_and_single_element(self) -> None:
        self.assertEqual(search_rotated([], 5), -1)
        self.assertEqual(search_rotated([1], 0), -1)
        self.assertEqual(search_rotated([1], 1), 0)


if __name__ == "__main__":
    unittest.main()
