"""Single Number (Bitwise XOR).

Problem Statement:
    Given a non-empty array of integers `nums` in which every element appears
    twice except for one element that appears exactly once, find and return
    that single element.

Complexity:
    Time: O(n) where n is the length of `nums`.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def single_number(nums: list[int]) -> int:
    """Return the unique element where every other element appears twice."""
    if not nums:
        raise ValueError("nums must contain at least one integer")

    result = 0
    for num in nums:
        result ^= num
    return result


class TestSingleNumber(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(single_number([2, 2, 1]), 1)
        self.assertEqual(single_number([4, 1, 2, 1, 2]), 4)

    def test_single_element(self) -> None:
        self.assertEqual(single_number([1]), 1)
        self.assertEqual(single_number([0]), 0)
        self.assertEqual(single_number([-99]), -99)

    def test_negative_and_zero_values(self) -> None:
        self.assertEqual(single_number([-1, -1, -2]), -2)
        self.assertEqual(single_number([0, 3, -4, 3, -4]), 0)
        self.assertEqual(single_number([-5, 7, 0, -5, 7]), 0)

    def test_large_values(self) -> None:
        big = 10**18
        self.assertEqual(single_number([big, -big, 42, -big, big]), 42)

    def test_empty_input_raises(self) -> None:
        with self.assertRaises(ValueError):
            single_number([])


if __name__ == "__main__":
    unittest.main()
