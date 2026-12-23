"""Sort Colors (Dutch National Flag).

Problem Statement:
    Given an array `nums` containing values `0`, `1`, and `2`, sort them in-place
    so that objects of the same value are adjacent, ordered `0`, `1`, `2`,
    without using the built-in sort function.

Complexity:
    Time: O(n) single pass over `nums` using three pointers.
    Space: O(1) auxiliary space (in-place).
"""

from __future__ import annotations

import unittest


def sort_colors(nums: list[int]) -> list[int]:
    """Sort `nums` containing 0s, 1s, and 2s in-place and return `nums`."""
    low = 0
    mid = 0
    high = len(nums) - 1

    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        elif nums[mid] == 2:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
        else:
            raise ValueError(f"unexpected color value: {nums[mid]}")

    return nums


class TestSortColors(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(sort_colors([2, 0, 2, 1, 1, 0]), [0, 0, 1, 1, 2, 2])
        self.assertEqual(sort_colors([2, 0, 1]), [0, 1, 2])

    def test_already_sorted_reversed_and_uniform(self) -> None:
        self.assertEqual(sort_colors([0, 1, 2]), [0, 1, 2])
        self.assertEqual(sort_colors([2, 2, 1, 1, 0, 0]), [0, 0, 1, 1, 2, 2])
        self.assertEqual(sort_colors([1, 1, 1]), [1, 1, 1])

    def test_empty_single_and_invalid(self) -> None:
        self.assertEqual(sort_colors([]), [])
        self.assertEqual(sort_colors([2]), [2])
        with self.assertRaises(ValueError):
            sort_colors([0, 3, 1])


if __name__ == "__main__":
    unittest.main()
