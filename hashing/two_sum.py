"""Two Sum.

Problem Statement:
    Given an array of integers `nums` and an integer `target`, return indices
    of the two distinct elements such that they add up to `target`. Return an
    empty list if no valid pair exists.

Complexity:
    Time: O(n) average time using a hash map, where n is the length of `nums`.
    Space: O(n) to store previously seen values and their indices.
"""

from __future__ import annotations

import unittest


def two_sum(nums: list[int], target: int) -> list[int]:
    """Return the indices of two numbers that add up to target, or []."""
    seen: dict[int, int] = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], index]
        seen[num] = index
    return []


class TestTwoSum(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(two_sum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(two_sum([3, 2, 4], 6), [1, 2])

    def test_duplicate_values(self) -> None:
        self.assertEqual(two_sum([3, 3], 6), [0, 1])
        self.assertEqual(two_sum([1, 5, 5, 2], 10), [1, 2])

    def test_negative_and_zero_values(self) -> None:
        self.assertEqual(two_sum([-3, 4, 3, 90], 0), [0, 2])
        self.assertEqual(two_sum([-10, -20, 5, -5], -25), [1, 3])

    def test_no_solution(self) -> None:
        self.assertEqual(two_sum([1, 2, 3], 10), [])

    def test_empty_and_single_element(self) -> None:
        self.assertEqual(two_sum([], 0), [])
        self.assertEqual(two_sum([5], 10), [])


if __name__ == "__main__":
    unittest.main()
