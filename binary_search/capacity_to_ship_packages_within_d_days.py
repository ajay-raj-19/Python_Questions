"""Capacity To Ship Packages Within D Days.

Problem Statement:
    Given an array of package `weights` (to be shipped in order) and an integer
    `days`, return the least weight capacity of the ship that will result in
    all packages being shipped within `days` days.

Complexity:
    Time: O(n log(sum(weights))) via binary search on the minimum ship capacity.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def ship_within_days(weights: list[int], days: int) -> int:
    """Return the minimum ship capacity needed to ship `weights` in `days`."""
    if days <= 0:
        raise ValueError("days must be positive")
    if not weights:
        return 0

    def can_ship(capacity: int) -> bool:
        used_days = 1
        current_load = 0
        for weight in weights:
            if current_load + weight > capacity:
                used_days += 1
                current_load = weight
            else:
                current_load += weight
        return used_days <= days

    left = max(weights)
    right = sum(weights)

    while left < right:
        mid = left + (right - left) // 2
        if can_ship(mid):
            right = mid
        else:
            left = mid + 1

    return left


class TestShipWithinDays(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5), 15)
        self.assertEqual(ship_within_days([3, 2, 2, 4, 1, 4], 3), 6)
        self.assertEqual(ship_within_days([1, 2, 3, 1, 1], 4), 3)

    def test_boundaries_and_invalid(self) -> None:
        self.assertEqual(ship_within_days([10, 20, 30], 1), 60)
        self.assertEqual(ship_within_days([10, 20, 30], 10), 30)
        self.assertEqual(ship_within_days([], 3), 0)
        with self.assertRaises(ValueError):
            ship_within_days([1, 2], 0)


if __name__ == "__main__":
    unittest.main()
