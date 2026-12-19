"""Koko Eating Bananas (Binary Search on Answer).

Problem Statement:
    Given a list of positive integer banana piles `piles` and an integer `h`
    representing the total hours available, find the minimum integer eating
    speed `k` (bananas per hour) such that all piles can be finished within
    `h` hours. Each hour Koko chooses a single pile and eats up to `k` bananas
    from it; leftover bananas in that pile wait until the next hour.

Complexity:
    Time: O(n log m), where n is the number of piles and m is max(piles).
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def min_eating_speed(piles: list[int], h: int) -> int:
    """Return the minimum integer eating speed to finish `piles` in `h` hours."""
    if not piles:
        return 0
    if any(pile <= 0 for pile in piles):
        raise ValueError("All pile sizes must be positive integers.")
    if h < len(piles):
        raise ValueError("Hours `h` must be at least the number of piles.")

    def hours_needed(speed: int) -> int:
        # Integer ceiling division avoids floating-point inaccuracy on large ints.
        return sum((pile + speed - 1) // speed for pile in piles)

    low, high = 1, max(piles)
    while low < high:
        mid = low + (high - low) // 2
        if hours_needed(mid) <= h:
            high = mid
        else:
            low = mid + 1

    return low


class TestMinEatingSpeed(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(min_eating_speed([3, 6, 7, 11], 8), 4)
        self.assertEqual(min_eating_speed([30, 11, 23, 4, 20], 5), 30)
        self.assertEqual(min_eating_speed([30, 11, 23, 4, 20], 6), 23)

    def test_empty_and_single_pile(self) -> None:
        self.assertEqual(min_eating_speed([], 5), 0)
        self.assertEqual(min_eating_speed([10], 1), 10)
        self.assertEqual(min_eating_speed([10], 10), 1)
        self.assertEqual(min_eating_speed([10], 100), 1)

    def test_exact_boundary_and_duplicates(self) -> None:
        self.assertEqual(min_eating_speed([5, 5, 5, 5], 4), 5)
        self.assertEqual(min_eating_speed([5, 5, 5, 5], 8), 3)
        self.assertEqual(min_eating_speed([1, 1, 1, 1], 10), 1)

    def test_large_pile_precision(self) -> None:
        big = 10**12
        self.assertEqual(min_eating_speed([big], 1), big)
        self.assertEqual(min_eating_speed([big], 2), big // 2)

    def test_invalid_inputs(self) -> None:
        with self.assertRaises(ValueError):
            min_eating_speed([3, 6, 7], 2)
        with self.assertRaises(ValueError):
            min_eating_speed([3, 0, 7], 5)
        with self.assertRaises(ValueError):
            min_eating_speed([-1, 4], 5)


if __name__ == "__main__":
    unittest.main()
