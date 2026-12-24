"""Subsets (Power Set).

Problem Statement:
    Given an integer array `nums` of unique elements, return all possible
    subsets (the power set). The solution set must not contain duplicate
    subsets and may be returned in any order.

Complexity:
    Time: O(n * 2^n) where n is len(nums) to generate and copy all 2^n subsets.
    Space: O(n) auxiliary recursion stack space (excluding output).
"""

from __future__ import annotations

import unittest


def subsets(nums: list[int]) -> list[list[int]]:
    """Return all subsets of unique integers in `nums`."""
    result: list[list[int]] = []
    current: list[int] = []

    def backtrack(start: int) -> None:
        result.append(current.copy())
        for idx in range(start, len(nums)):
            current.append(nums[idx])
            backtrack(idx + 1)
            current.pop()

    backtrack(0)
    return result


class TestSubsets(unittest.TestCase):
    def test_standard_case(self) -> None:
        got = sorted(subsets([1, 2, 3]))
        expected = sorted([[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
        self.assertEqual(got, expected)

    def test_single_and_empty(self) -> None:
        self.assertEqual(subsets([]), [[]])
        self.assertEqual(sorted(subsets([0])), sorted([[], [0]]))

    def test_negative_numbers_count(self) -> None:
        got = subsets([-2, -1, 4, 7])
        self.assertEqual(len(got), 16)
        self.assertEqual(len({tuple(item) for item in got}), 16)


if __name__ == "__main__":
    unittest.main()
