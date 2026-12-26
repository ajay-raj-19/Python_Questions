"""Combination Sum II.

Problem Statement:
    Given a collection of candidate numbers `candidates` (which may contain
    duplicates) and a `target`, find all unique combinations in `candidates`
    where the candidate numbers sum to `target`. Each element may be used at
    most once per combination.

Complexity:
    Time: O(2^n) in the worst case for backtracking with duplicate pruning.
    Space: O(n) for the recursion stack and current combination buffer.
"""

from __future__ import annotations

import unittest


def combination_sum2(candidates: list[int], target: int) -> list[list[int]]:
    """Return all unique combinations from `candidates` summing to `target`."""
    nums = sorted(candidates)
    results: list[list[int]] = []
    current: list[int] = []

    def backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            results.append(current.copy())
            return

        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            if nums[i] > remaining:
                break
            current.append(nums[i])
            backtrack(i + 1, remaining - nums[i])
            current.pop()

    backtrack(0, target)
    return results


class TestCombinationSumII(unittest.TestCase):
    def test_standard_cases(self) -> None:
        got = sorted(combination_sum2([10, 1, 2, 7, 6, 1, 5], 8))
        expected = sorted([[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]])
        self.assertEqual(got, expected)

        self.assertEqual(
            sorted(combination_sum2([2, 5, 2, 1, 2], 5)),
            sorted([[1, 2, 2], [5]]),
        )

    def test_no_duplicates_and_no_solution(self) -> None:
        self.assertEqual(combination_sum2([1, 1, 1], 2), [[1, 1]])
        self.assertEqual(combination_sum2([3, 4, 5], 2), [])
        self.assertEqual(combination_sum2([], 5), [])


if __name__ == "__main__":
    unittest.main()
