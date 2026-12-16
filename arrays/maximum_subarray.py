"""Maximum Subarray (Kadane's Algorithm).

Problem Statement:
    Given an integer array `nums`, find the contiguous non-empty subarray
    (containing at least one number) which has the largest sum and return its sum.

Complexity:
    Time: O(n) where n is the length of `nums`.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def max_subarray(nums: list[int]) -> int:
    """Return the maximum sum of a contiguous non-empty subarray."""
    if not nums:
        raise ValueError("nums must contain at least one integer")

    current_sum = nums[0]
    best_sum = nums[0]
    for num in nums[1:]:
        current_sum = max(num, current_sum + num)
        best_sum = max(best_sum, current_sum)
    return best_sum


class TestMaxSubarray(unittest.TestCase):
    def test_mixed_values(self) -> None:
        self.assertEqual(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)

    def test_single_element(self) -> None:
        self.assertEqual(max_subarray([1]), 1)
        self.assertEqual(max_subarray([-7]), -7)

    def test_all_positive(self) -> None:
        self.assertEqual(max_subarray([5, 4, -1, 7, 8]), 23)
        self.assertEqual(max_subarray([1, 2, 3, 4]), 10)

    def test_all_negative(self) -> None:
        self.assertEqual(max_subarray([-5, -2, -9, -1, -4]), -1)

    def test_duplicates_and_zeros(self) -> None:
        self.assertEqual(max_subarray([0, 0, -1, 0, 0]), 0)
        self.assertEqual(max_subarray([-2, 2, 2, -1, 2]), 5)

    def test_empty_input_raises(self) -> None:
        with self.assertRaises(ValueError):
            max_subarray([])


if __name__ == "__main__":
    unittest.main()
