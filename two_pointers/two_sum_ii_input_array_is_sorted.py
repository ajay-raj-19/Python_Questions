"""Two Sum II - Input Array Is Sorted.

Problem Statement:
    Given a 1-indexed array of integers `numbers` sorted in non-decreasing
    order, find two numbers at distinct positions such that they add up to
    `target`. Return their 1-based indices `[index1, index2]`.

Complexity:
    Time: O(n) where n is len(numbers) using converging two pointers.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    """Return 1-based indices `[i, j]` with `numbers[i-1] + numbers[j-1] == target`."""
    left, right = 0, len(numbers) - 1

    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1

    raise ValueError("no two elements sum to target")


class TestTwoSumSorted(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(two_sum_sorted([2, 7, 11, 15], 9), [1, 2])
        self.assertEqual(two_sum_sorted([2, 3, 4], 6), [1, 3])
        self.assertEqual(two_sum_sorted([-1, 0], -1), [1, 2])

    def test_duplicates_and_negatives(self) -> None:
        self.assertEqual(two_sum_sorted([-5, -3, 0, 3, 3, 8], 6), [4, 5])
        self.assertEqual(two_sum_sorted([-10, -3, 1, 5, 12], -13), [1, 2])

    def test_no_solution_raises(self) -> None:
        with self.assertRaises(ValueError):
            two_sum_sorted([1, 2, 3], 10)
        with self.assertRaises(ValueError):
            two_sum_sorted([], 0)


if __name__ == "__main__":
    unittest.main()
