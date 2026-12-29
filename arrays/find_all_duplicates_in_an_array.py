"""Find All Duplicates in an Array.

Problem Statement:
    Given an integer array `nums` of length `n` where every integer is in
    `[1, n]` and each integer appears once or twice, return a list of all
    integers that appear twice in `O(n)` time and `O(1)` extra space.

Complexity:
    Time: O(n) where n is len(nums) via in-place sign marking.
    Space: O(1) auxiliary space (excluding the returned list of duplicates).
"""

from __future__ import annotations

import unittest


def find_duplicates(nums: list[int]) -> list[int]:
    """Return all integers in `nums` that appear twice without mutating caller input."""
    arr = nums[:]
    n = len(arr)
    duplicates: list[int] = []

    for value in arr:
        idx = abs(value) - 1
        if idx < 0 or idx >= n:
            raise ValueError(f"element {abs(value)} out of range [1, {n}]")
        if arr[idx] < 0:
            duplicates.append(abs(value))
        else:
            arr[idx] = -arr[idx]

    return duplicates


class TestFindDuplicates(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(sorted(find_duplicates([4, 3, 2, 7, 8, 2, 3, 1])), [2, 3])
        self.assertEqual(find_duplicates([1, 1, 2]), [1])
        self.assertEqual(find_duplicates([1]), [])

    def test_empty_and_no_duplicates(self) -> None:
        self.assertEqual(find_duplicates([]), [])
        self.assertEqual(find_duplicates([1, 2, 3, 4]), [])

    def test_out_of_range_raises(self) -> None:
        with self.assertRaises(ValueError):
            find_duplicates([0, 1, 2])
        with self.assertRaises(ValueError):
            find_duplicates([1, 5, 2])


if __name__ == "__main__":
    unittest.main()
