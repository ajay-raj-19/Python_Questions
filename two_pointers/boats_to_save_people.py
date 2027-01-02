"""Boats to Save People.

Problem Statement:
    Given an array `people` where `people[i]` is the weight of the `i`-th
    person and an infinite number of boats each with maximum capacity `limit`
    (carrying at most 2 people at once), return the minimum number of boats to
    carry everyone.

Complexity:
    Time: O(n log n) due to sorting `people`, followed by an O(n) two-pointer pass.
    Space: O(n) for the sorted copy of `people` (leaving caller input intact).
"""

from __future__ import annotations

import unittest


def num_rescue_boats(people: list[int], limit: int) -> int:
    """Return the minimum number of 2-person boats of capacity `limit` needed."""
    if limit <= 0:
        raise ValueError("limit must be positive")
    if not people:
        return 0

    weights = sorted(people)
    if weights[0] <= 0 or weights[-1] > limit:
        raise ValueError("each person weight must satisfy 1 <= weight <= limit")

    left = 0
    right = len(weights) - 1
    boats = 0

    while left <= right:
        if left < right and weights[left] + weights[right] <= limit:
            left += 1
        right -= 1
        boats += 1

    return boats


class TestBoatsToSavePeople(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(num_rescue_boats([1, 2], 3), 1)
        self.assertEqual(num_rescue_boats([3, 2, 2, 1], 3), 3)
        self.assertEqual(num_rescue_boats([3, 5, 3, 4], 5), 4)

    def test_boundaries_and_invalid(self) -> None:
        self.assertEqual(num_rescue_boats([], 5), 0)
        self.assertEqual(num_rescue_boats([5], 5), 1)
        self.assertEqual(num_rescue_boats([2, 2, 2, 2], 4), 2)
        with self.assertRaises(ValueError):
            num_rescue_boats([6], 5)
        with self.assertRaises(ValueError):
            num_rescue_boats([1], 0)


if __name__ == "__main__":
    unittest.main()
