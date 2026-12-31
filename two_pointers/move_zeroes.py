"""Move Zeroes.

Problem Statement:
    Given an integer array `nums`, move all `0`s to the end of it in-place
    while maintaining the relative order of the non-zero elements.

Complexity:
    Time: O(n) where n is len(nums) via a write-index two-pointer pass.
    Space: O(1) auxiliary space (in-place).
"""

from __future__ import annotations

import unittest


def move_zeroes(nums: list[int]) -> list[int]:
    """Move all zeroes in `nums` to the end in-place and return `nums`."""
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            if read != write:
                nums[write], nums[read] = nums[read], nums[write]
            write += 1
    return nums


class TestMoveZeroes(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(move_zeroes([0, 1, 0, 3, 12]), [1, 3, 12, 0, 0])
        self.assertEqual(move_zeroes([0]), [0])

    def test_no_zeroes_all_zeroes_and_negatives(self) -> None:
        self.assertEqual(move_zeroes([1, 2, 3]), [1, 2, 3])
        self.assertEqual(move_zeroes([0, 0, 0]), [0, 0, 0])
        self.assertEqual(move_zeroes([0, -2, 0, 5, 0]), [-2, 5, 0, 0, 0])
        self.assertEqual(move_zeroes([]), [])


if __name__ == "__main__":
    unittest.main()
