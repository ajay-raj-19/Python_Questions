"""Fruit Into Baskets (Longest Subarray with At Most 2 Distinct Values).

Problem Statement:
    Given an integer array `fruits` where `fruits[i]` is the type of fruit the
    `i`-th tree produces, return the length of the longest contiguous subarray
    containing at most 2 distinct fruit types.

Complexity:
    Time: O(n) where n is len(fruits) using a sliding window.
    Space: O(1) auxiliary space (at most 3 keys in the frequency map).
"""

from __future__ import annotations

from collections import defaultdict
import unittest


def total_fruit(fruits: list[int]) -> int:
    """Return the max number of fruits collectable in 2 baskets contiguously."""
    counts: dict[int, int] = defaultdict(int)
    left = 0
    best = 0

    for right, fruit in enumerate(fruits):
        counts[fruit] += 1
        while len(counts) > 2:
            left_fruit = fruits[left]
            counts[left_fruit] -= 1
            if counts[left_fruit] == 0:
                del counts[left_fruit]
            left += 1
        best = max(best, right - left + 1)

    return best


class TestFruitIntoBaskets(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(total_fruit([1, 2, 1]), 3)
        self.assertEqual(total_fruit([0, 1, 2, 2]), 3)
        self.assertEqual(total_fruit([1, 2, 3, 2, 2]), 4)
        self.assertEqual(total_fruit([3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]), 5)

    def test_empty_and_uniform(self) -> None:
        self.assertEqual(total_fruit([]), 0)
        self.assertEqual(total_fruit([7]), 1)
        self.assertEqual(total_fruit([4, 4, 4, 4]), 4)


if __name__ == "__main__":
    unittest.main()
