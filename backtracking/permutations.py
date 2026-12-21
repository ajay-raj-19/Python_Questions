"""Permutations.

Problem Statement:
    Given an array `nums` of distinct integers, return all possible permutations
    of the elements in any order. Also supports generating unique permutations
    when duplicates are present via `permute_unique`.

Complexity:
    Time: O(n * n!) where n is the length of `nums` (n! permutations, each copied in O(n)).
    Space: O(n) auxiliary recursion stack space (excluding the output list).
"""

from __future__ import annotations

import unittest


def permute(nums: list[int]) -> list[list[int]]:
    """Return all permutations of a list of distinct integers."""
    result: list[list[int]] = []
    n = len(nums)
    arr = nums[:]

    def backtrack(start: int) -> None:
        if start == n:
            result.append(arr[:])
            return
        for i in range(start, n):
            arr[start], arr[i] = arr[i], arr[start]
            backtrack(start + 1)
            arr[start], arr[i] = arr[i], arr[start]

    if n > 0:
        backtrack(0)
    return result


def permute_unique(nums: list[int]) -> list[list[int]]:
    """Return all unique permutations of a list that may contain duplicates."""
    result: list[list[int]] = []
    n = len(nums)
    if n == 0:
        return result

    arr = sorted(nums)
    used = [False] * n
    path: list[int] = []

    def backtrack() -> None:
        if len(path) == n:
            result.append(path[:])
            return
        for i in range(n):
            if used[i]:
                continue
            if i > 0 and arr[i] == arr[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            path.append(arr[i])
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return result


class TestPermutations(unittest.TestCase):
    def test_standard_cases(self) -> None:
        res = permute([1, 2, 3])
        expected = [
            [1, 2, 3],
            [1, 3, 2],
            [2, 1, 3],
            [2, 3, 1],
            [3, 1, 2],
            [3, 2, 1],
        ]
        self.assertEqual(sorted(res), sorted(expected))
        self.assertEqual(sorted(permute([0, 1])), [[0, 1], [1, 0]])

    def test_empty_and_single_element(self) -> None:
        self.assertEqual(permute([]), [])
        self.assertEqual(permute([42]), [[42]])
        self.assertEqual(permute_unique([]), [])
        self.assertEqual(permute_unique([42]), [[42]])

    def test_negative_values(self) -> None:
        res = permute([-1, 0, 1])
        self.assertEqual(len(res), 6)
        self.assertEqual(len({tuple(p) for p in res}), 6)
        self.assertIn([-1, 1, 0], res)

    def test_duplicates_unique_permutations(self) -> None:
        self.assertEqual(
            sorted(permute_unique([1, 1, 2])),
            [[1, 1, 2], [1, 2, 1], [2, 1, 1]],
        )
        self.assertEqual(permute_unique([7, 7, 7]), [[7, 7, 7]])

    def test_does_not_mutate_input(self) -> None:
        nums = [3, 1, 2]
        permute(nums)
        permute_unique(nums)
        self.assertEqual(nums, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
