"""Jump Game (Greedy Farthest Reach).

Problem Statement:
    Given an integer array `nums` where each element represents the maximum
    jump length from that position, start at index 0 and determine whether
    you can reach the last index.

Complexity:
    Time: O(n) where n is the length of `nums`.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def can_jump(nums: list[int]) -> bool:
    """Return True if the last index is reachable from index 0."""
    if not nums:
        return False

    farthest = 0
    last_index = len(nums) - 1
    for i, jump in enumerate(nums):
        if i > farthest:
            return False
        if jump < 0:
            raise ValueError("Jump lengths must be non-negative")
        farthest = max(farthest, i + jump)
        if farthest >= last_index:
            return True
    return True


class TestCanJump(unittest.TestCase):
    def test_reachable_cases(self) -> None:
        self.assertTrue(can_jump([2, 3, 1, 1, 4]))
        self.assertTrue(can_jump([2, 0, 0]))
        self.assertTrue(can_jump([5, 0, 0, 0]))

    def test_unreachable_cases(self) -> None:
        self.assertFalse(can_jump([3, 2, 1, 0, 4]))
        self.assertFalse(can_jump([0, 2, 3]))
        self.assertFalse(can_jump([1, 0, 1, 0]))

    def test_empty_and_single_element(self) -> None:
        self.assertFalse(can_jump([]))
        self.assertTrue(can_jump([0]))
        self.assertTrue(can_jump([4]))

    def test_all_zeros_multiple(self) -> None:
        self.assertFalse(can_jump([0, 0]))
        self.assertFalse(can_jump([0, 0, 0]))

    def test_exact_landing(self) -> None:
        self.assertTrue(can_jump([1, 1, 1, 1, 0]))
        self.assertTrue(can_jump([2, 0, 1, 0]))

    def test_negative_jump_raises(self) -> None:
        with self.assertRaises(ValueError):
            can_jump([1, -1, 2])


if __name__ == "__main__":
    unittest.main()
