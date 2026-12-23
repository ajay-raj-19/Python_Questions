"""Jump Game II.

Problem Statement:
    Given an array of non-negative integers `nums` where `nums[i]` represents
    the maximum jump length from index `i`, return the minimum number of jumps
    to reach the last index. Raise ValueError if the end is unreachable.

Complexity:
    Time: O(n) where n is the length of `nums` using a greedy BFS-level scan.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def jump(nums: list[int]) -> int:
    """Return the minimum number of jumps needed to reach the last index."""
    if not nums:
        raise ValueError("nums must contain at least one element")
    if len(nums) == 1:
        return 0

    jumps = 0
    current_end = 0
    farthest = 0

    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            if farthest <= i:
                raise ValueError("last index is unreachable")
            jumps += 1
            current_end = farthest
            if current_end >= len(nums) - 1:
                return jumps

    raise ValueError("last index is unreachable")


class TestJumpGameII(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(jump([2, 3, 1, 1, 4]), 2)
        self.assertEqual(jump([2, 3, 0, 1, 4]), 2)
        self.assertEqual(jump([1, 2, 1, 1, 1]), 3)

    def test_single_element_and_large_first_jump(self) -> None:
        self.assertEqual(jump([0]), 0)
        self.assertEqual(jump([5, 1, 1, 1]), 1)

    def test_unreachable_or_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            jump([])
        with self.assertRaises(ValueError):
            jump([0, 2, 3])
        with self.assertRaises(ValueError):
            jump([1, 0, 2])


if __name__ == "__main__":
    unittest.main()
