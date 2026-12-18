"""Longest Increasing Subsequence (Patience Sorting + Binary Search).

Problem Statement:
    Given an integer array `nums`, return the length of the longest strictly
    increasing subsequence.

Complexity:
    Time: O(n log n) where n is the length of `nums`.
    Space: O(n) for the `tails` array.
"""

from __future__ import annotations

from bisect import bisect_left
import unittest


def length_of_lis(nums: list[int]) -> int:
    """Return the length of the longest strictly increasing subsequence."""
    tails: list[int] = []
    for num in nums:
        idx = bisect_left(tails, num)
        if idx == len(tails):
            tails.append(num)
        else:
            tails[idx] = num
    return len(tails)


class TestLengthOfLIS(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(length_of_lis([0, 1, 0, 3, 2, 3]), 4)

    def test_empty_and_single_element(self) -> None:
        self.assertEqual(length_of_lis([]), 0)
        self.assertEqual(length_of_lis([42]), 1)

    def test_all_equal_and_strictly_decreasing(self) -> None:
        self.assertEqual(length_of_lis([7, 7, 7, 7, 7]), 1)
        self.assertEqual(length_of_lis([9, 7, 5, 3, 1]), 1)

    def test_strictly_increasing(self) -> None:
        self.assertEqual(length_of_lis([1, 2, 3, 4, 5]), 5)

    def test_negative_and_duplicate_values(self) -> None:
        self.assertEqual(length_of_lis([-10, -5, -8, -3, -3, -1]), 4)
        self.assertEqual(length_of_lis([-1, -2, -3, 0, 0, 1]), 3)


if __name__ == "__main__":
    unittest.main()
