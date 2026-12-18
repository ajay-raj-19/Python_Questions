"""Combination Sum (Backtracking with Pruning).

Problem Statement:
    Given an array of distinct positive integers `candidates` and a target
    integer `target`, return all unique combinations of `candidates` where the
    chosen numbers sum to `target`. The same number may be chosen from
    `candidates` an unlimited number of times. Two combinations are unique if
    the frequency of at least one chosen number differs.

Complexity:
    Time: O(N^(T/M + 1)) where N is the number of candidates, T is `target`,
        and M is the minimum candidate value.
    Space: O(T/M) recursion stack and current path (excluding output).
"""

from __future__ import annotations

import unittest


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    """Return all unique combinations of `candidates` summing to `target`."""
    if any(c <= 0 for c in candidates):
        raise ValueError("All candidates must be positive integers")

    sorted_candidates = sorted(set(candidates))
    results: list[list[int]] = []
    path: list[int] = []

    def backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            results.append(path.copy())
            return

        for i in range(start, len(sorted_candidates)):
            value = sorted_candidates[i]
            if value > remaining:
                break
            path.append(value)
            backtrack(i, remaining - value)
            path.pop()

    backtrack(0, target)
    return results


class TestCombinationSum(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(combination_sum([2, 3, 6, 7], 7), [[2, 2, 3], [7]])
        self.assertEqual(
            combination_sum([2, 3, 5], 8),
            [[2, 2, 2, 2], [2, 3, 3], [3, 5]],
        )

    def test_no_solution(self) -> None:
        self.assertEqual(combination_sum([2], 1), [])
        self.assertEqual(combination_sum([4, 6], 5), [])

    def test_empty_candidates(self) -> None:
        self.assertEqual(combination_sum([], 5), [])
        self.assertEqual(combination_sum([], 0), [[]])

    def test_single_candidate_and_zero_target(self) -> None:
        self.assertEqual(combination_sum([3], 9), [[3, 3, 3]])
        self.assertEqual(combination_sum([2, 3], 0), [[]])
        self.assertEqual(combination_sum([2, 3], -1), [])

    def test_unsorted_and_duplicate_candidates(self) -> None:
        self.assertEqual(combination_sum([7, 3, 2, 6, 3], 7), [[2, 2, 3], [7]])

    def test_non_positive_candidate_raises(self) -> None:
        with self.assertRaises(ValueError):
            combination_sum([0, 2], 4)
        with self.assertRaises(ValueError):
            combination_sum([-2, 3], 3)


if __name__ == "__main__":
    unittest.main()
