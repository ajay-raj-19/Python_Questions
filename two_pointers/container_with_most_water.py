"""Container With Most Water.

Problem Statement:
    Given an integer array `height` of length n where each element represents a
    vertical line at index i of height `height[i]`, find two lines that together
    with the x-axis form a container holding the maximum amount of water.

Complexity:
    Time: O(n) where n is the length of `height`.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def max_area(height: list[int]) -> int:
    """Return the maximum water area formed by any two vertical lines."""
    left = 0
    right = len(height) - 1
    best = 0

    while left < right:
        width = right - left
        best = max(best, min(height[left], height[right]) * width)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return best


class TestMaxArea(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)
        self.assertEqual(max_area([1, 1]), 1)

    def test_monotonic_heights(self) -> None:
        self.assertEqual(max_area([1, 2, 3, 4, 5]), 6)
        self.assertEqual(max_area([5, 4, 3, 2, 1]), 6)

    def test_duplicates_and_zeros(self) -> None:
        self.assertEqual(max_area([0, 0, 0]), 0)
        self.assertEqual(max_area([4, 4, 4, 4]), 12)

    def test_empty_and_single_element(self) -> None:
        self.assertEqual(max_area([]), 0)
        self.assertEqual(max_area([10]), 0)


if __name__ == "__main__":
    unittest.main()
