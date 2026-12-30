"""First Missing Positive.

Problem Statement:
    Given an unsorted integer array `nums`, return the smallest missing
    positive integer in `O(n)` time and `O(1)` auxiliary space.

Complexity:
    Time: O(n) where n is len(nums) via cyclic in-place placement.
    Space: O(1) auxiliary space (operating on a copy only to preserve caller
           input; or in-place in O(1) extra space).
"""

from __future__ import annotations

import unittest


def first_missing_positive(nums: list[int]) -> int:
    """Return the smallest missing positive integer >= 1."""
    arr = nums[:]
    n = len(arr)

    for i in range(n):
        while 1 <= arr[i] <= n and arr[arr[i] - 1] != arr[i]:
            target_idx = arr[i] - 1
            arr[i], arr[target_idx] = arr[target_idx], arr[i]

    for i, value in enumerate(arr):
        if value != i + 1:
            return i + 1

    return n + 1


class TestFirstMissingPositive(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(first_missing_positive([1, 2, 0]), 3)
        self.assertEqual(first_missing_positive([3, 4, -1, 1]), 2)
        self.assertEqual(first_missing_positive([7, 8, 9, 11, 12]), 1)

    def test_duplicates_and_contiguous(self) -> None:
        self.assertEqual(first_missing_positive([1, 1, 2, 2]), 3)
        self.assertEqual(first_missing_positive([1, 2, 3, 4]), 5)
        self.assertEqual(first_missing_positive([]), 1)
        self.assertEqual(first_missing_positive([-5, 0]), 1)


if __name__ == "__main__":
    unittest.main()
