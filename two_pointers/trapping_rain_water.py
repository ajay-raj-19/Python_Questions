"""Trapping Rain Water.

Problem Statement:
    Given n non-negative integers representing an elevation map where the width
    of each bar is 1, compute how much water it can trap after raining.

Complexity:
    Time: O(n) where n is the length of `height`.
    Space: O(1) auxiliary space using two pointers.
"""

from __future__ import annotations

import unittest


def trap(height: list[int]) -> int:
    """Return the total units of rain water trapped by the elevation map."""
    if len(height) < 3:
        return 0

    left = 0
    right = len(height) - 1
    left_max = height[left]
    right_max = height[right]
    water = 0

    while left < right:
        if left_max <= right_max:
            left += 1
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]
        else:
            right -= 1
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]

    return water


class TestTrapRainWater(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
        self.assertEqual(trap([4, 2, 0, 3, 2, 5]), 9)

    def test_empty_and_short_arrays(self) -> None:
        self.assertEqual(trap([]), 0)
        self.assertEqual(trap([5]), 0)
        self.assertEqual(trap([5, 1]), 0)

    def test_monotonic_and_flat(self) -> None:
        self.assertEqual(trap([1, 2, 3, 4, 5]), 0)
        self.assertEqual(trap([5, 4, 3, 2, 1]), 0)
        self.assertEqual(trap([3, 3, 3, 3]), 0)
        self.assertEqual(trap([0, 0, 0]), 0)

    def test_symmetric_and_multiple_valleys(self) -> None:
        self.assertEqual(trap([3, 0, 3]), 3)
        self.assertEqual(trap([3, 0, 2, 0, 4]), 7)
        self.assertEqual(trap([2, 0, 2, 0, 2]), 4)


if __name__ == "__main__":
    unittest.main()
