"""Rotate Array.

Problem Statement:
    Given an integer array `nums`, rotate the array to the right by `k` steps
    in-place, where `k` is non-negative.

Complexity:
    Time: O(n) where n is len(nums) using three in-place reversals.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def rotate(nums: list[int], k: int) -> list[int]:
    """Rotate `nums` right by `k` positions in-place and return `nums`."""
    if k < 0:
        raise ValueError("k must be non-negative")
    n = len(nums)
    if n <= 1:
        return nums

    steps = k % n
    if steps == 0:
        return nums

    def reverse(left: int, right: int) -> None:
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    reverse(0, n - 1)
    reverse(0, steps - 1)
    reverse(steps, n - 1)
    return nums


class TestRotateArray(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(rotate([1, 2, 3, 4, 5, 6, 7], 3), [5, 6, 7, 1, 2, 3, 4])
        self.assertEqual(rotate([-1, -100, 3, 99], 2), [3, 99, -1, -100])

    def test_k_larger_than_length_and_zero(self) -> None:
        self.assertEqual(rotate([1, 2, 3], 4), [3, 1, 2])
        self.assertEqual(rotate([1, 2, 3], 0), [1, 2, 3])
        self.assertEqual(rotate([1, 2, 3], 6), [1, 2, 3])

    def test_empty_single_and_negative_k(self) -> None:
        self.assertEqual(rotate([], 5), [])
        self.assertEqual(rotate([9], 3), [9])
        with self.assertRaises(ValueError):
            rotate([1, 2], -1)


if __name__ == "__main__":
    unittest.main()
