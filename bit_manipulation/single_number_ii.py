"""Single Number II (Bitwise State Machine).

Problem Statement:
    Given an integer array `nums` where every element appears exactly three
    times except for one element which appears once, find and return that single
    element in O(n) time and O(1) extra space.

Complexity:
    Time: O(n) where n is len(nums).
    Space: O(1) auxiliary space using two bit-accumulator masks.
"""

from __future__ import annotations

import unittest


def single_number_ii(nums: list[int]) -> int:
    """Return the element appearing once when all others appear three times."""
    if not nums:
        raise ValueError("nums must not be empty")

    ones = 0
    twos = 0
    for num in nums:
        ones = (ones ^ num) & ~twos
        twos = (twos ^ num) & ~ones
    return ones


class TestSingleNumberII(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(single_number_ii([2, 2, 3, 2]), 3)
        self.assertEqual(single_number_ii([0, 1, 0, 1, 0, 1, 99]), 99)

    def test_negatives_and_single_element(self) -> None:
        self.assertEqual(single_number_ii([-5, -5, -5, -12]), -12)
        self.assertEqual(single_number_ii([4, 4, 4, 0]), 0)
        self.assertEqual(single_number_ii([7]), 7)

    def test_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            single_number_ii([])


if __name__ == "__main__":
    unittest.main()
