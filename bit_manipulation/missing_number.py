"""Missing Number (Bitwise XOR).

Problem Statement:
    Given an array `nums` containing `n` distinct numbers in the range
    `[0, n]`, return the only number in the range that is missing from `nums`.

Complexity:
    Time: O(n) single pass over `nums`.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def missing_number(nums: list[int]) -> int:
    """Return the missing integer in `[0, len(nums)]` using XOR."""
    xor_val = len(nums)
    for idx, num in enumerate(nums):
        xor_val ^= idx ^ num
    return xor_val


class TestMissingNumber(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(missing_number([3, 0, 1]), 2)
        self.assertEqual(missing_number([0, 1]), 2)
        self.assertEqual(missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]), 8)

    def test_boundary_cases(self) -> None:
        self.assertEqual(missing_number([]), 0)
        self.assertEqual(missing_number([0]), 1)
        self.assertEqual(missing_number([1]), 0)


if __name__ == "__main__":
    unittest.main()
