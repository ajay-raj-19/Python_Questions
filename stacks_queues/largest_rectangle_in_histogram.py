"""Largest Rectangle in Histogram (Monotonic Increasing Stack).

Problem Statement:
    Given a list of non-negative integers `heights` representing the heights
    of histogram bars where each bar has width 1, return the area of the
    largest rectangle that can be formed in the histogram.

Complexity:
    Time: O(n), where n is the number of bars (each index is pushed and popped
          at most once).
    Space: O(n) for the monotonic stack.
"""

from __future__ import annotations

import unittest


def largest_rectangle_area(heights: list[int]) -> int:
    """Return the maximum rectangular area in the histogram."""
    if not heights:
        return 0

    for h in heights:
        if h < 0:
            raise ValueError(f"Bar height must be non-negative, got {h}.")

    stack: list[int] = []  # indices with strictly increasing bar heights
    max_area = 0
    n = len(heights)

    for i in range(n + 1):
        curr_height = 0 if i == n else heights[i]
        while stack and heights[stack[-1]] >= curr_height:
            height = heights[stack.pop()]
            left_bound = stack[-1] if stack else -1
            width = i - left_bound - 1
            area = height * width
            if area > max_area:
                max_area = area
        stack.append(i)

    return max_area


class TestLargestRectangleInHistogram(unittest.TestCase):
    def test_classic_examples(self) -> None:
        self.assertEqual(largest_rectangle_area([2, 1, 5, 6, 2, 3]), 10)
        self.assertEqual(largest_rectangle_area([2, 4]), 4)

    def test_empty_and_single_bar(self) -> None:
        self.assertEqual(largest_rectangle_area([]), 0)
        self.assertEqual(largest_rectangle_area([0]), 0)
        self.assertEqual(largest_rectangle_area([7]), 7)

    def test_monotonic_and_flat_histograms(self) -> None:
        self.assertEqual(largest_rectangle_area([1, 2, 3, 4, 5]), 9)
        self.assertEqual(largest_rectangle_area([5, 4, 3, 2, 1]), 9)
        self.assertEqual(largest_rectangle_area([4, 4, 4, 4]), 16)

    def test_with_zero_heights(self) -> None:
        self.assertEqual(largest_rectangle_area([2, 1, 0, 3, 3]), 6)
        self.assertEqual(largest_rectangle_area([0, 0, 0]), 0)

    def test_negative_height_raises(self) -> None:
        with self.assertRaises(ValueError):
            largest_rectangle_area([2, -1, 3])


if __name__ == "__main__":
    unittest.main()
