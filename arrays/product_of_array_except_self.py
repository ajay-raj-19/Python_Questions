"""Product of Array Except Self (Prefix and Suffix Products).

Problem Statement:
    Given an integer array `nums`, return an array `answer` such that
    `answer[i]` is equal to the product of all elements of `nums` except
    `nums[i]`, without using the division operator.

Complexity:
    Time: O(n), where n is the length of `nums` (two linear passes).
    Space: O(1) auxiliary space (excluding the output array).
"""

from __future__ import annotations

import unittest


def product_except_self(nums: list[int]) -> list[int]:
    """Return an array where index i holds the product of all nums[j] (j != i)."""
    n = len(nums)
    if n == 0:
        return []
    if n == 1:
        return [1]

    result = [1] * n

    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result


class TestProductExceptSelf(unittest.TestCase):
    def test_standard_positive_array(self) -> None:
        self.assertEqual(product_except_self([1, 2, 3, 4]), [24, 12, 8, 6])

    def test_with_single_zero(self) -> None:
        self.assertEqual(product_except_self([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0])

    def test_with_multiple_zeros(self) -> None:
        self.assertEqual(product_except_self([0, 2, 0, 4]), [0, 0, 0, 0])

    def test_negative_and_duplicate_values(self) -> None:
        self.assertEqual(product_except_self([-2, -2, 3, -1]), [6, 6, -4, 12])

    def test_empty_and_single_element(self) -> None:
        self.assertEqual(product_except_self([]), [])
        self.assertEqual(product_except_self([5]), [1])
        self.assertEqual(product_except_self([0]), [1])

    def test_two_elements(self) -> None:
        self.assertEqual(product_except_self([3, 7]), [7, 3])


if __name__ == "__main__":
    unittest.main()
