"""Next Permutation.

Problem Statement:
    Rearrange a list of integers `nums` in-place into its lexicographically next
    greater permutation. If no greater permutation exists (the list is sorted in
    descending order), rearrange it into the lowest possible order (ascending).

Complexity:
    Time: O(n) where n is the length of `nums`.
    Space: O(1) auxiliary space (in-place swaps and reversal).
"""

from __future__ import annotations

import unittest


def next_permutation(nums: list[int]) -> list[int]:
    """Transform `nums` in-place into the next lexicographical permutation."""
    n = len(nums)
    if n <= 1:
        return nums

    pivot = n - 2
    while pivot >= 0 and nums[pivot] >= nums[pivot + 1]:
        pivot -= 1

    if pivot >= 0:
        successor = n - 1
        while nums[successor] <= nums[pivot]:
            successor -= 1
        nums[pivot], nums[successor] = nums[successor], nums[pivot]

    left, right = pivot + 1, n - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

    return nums


class TestNextPermutation(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(next_permutation([1, 2, 3]), [1, 3, 2])
        self.assertEqual(next_permutation([1, 1, 5]), [1, 5, 1])
        self.assertEqual(next_permutation([1, 3, 2]), [2, 1, 3])

    def test_descending_wraps_to_ascending(self) -> None:
        self.assertEqual(next_permutation([3, 2, 1]), [1, 2, 3])
        self.assertEqual(next_permutation([5, 5, 2, 1]), [1, 2, 5, 5])

    def test_duplicates_single_and_empty(self) -> None:
        self.assertEqual(next_permutation([1, 5, 1]), [5, 1, 1])
        self.assertEqual(next_permutation([4]), [4])
        self.assertEqual(next_permutation([]), [])


if __name__ == "__main__":
    unittest.main()
