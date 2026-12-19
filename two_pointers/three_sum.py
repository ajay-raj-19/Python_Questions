"""3Sum (Sorting and Two Pointers).

Problem Statement:
    Given an integer list `nums`, return all unique triplets
    `[nums[i], nums[j], nums[k]]` such that `i`, `j`, and `k` are distinct
    indices and `nums[i] + nums[j] + nums[k] == 0`. The solution must not
    contain duplicate triplets.

Complexity:
    Time: O(n^2), where n is the length of `nums` (sorting takes O(n log n)
        and the nested two-pointer sweep takes O(n^2)).
    Space: O(n) for the sorted copy of `nums`, excluding the output list.
"""

from __future__ import annotations

import unittest


def three_sum(nums: list[int]) -> list[list[int]]:
    """Return all unique triplets in `nums` that sum to zero."""
    if len(nums) < 3:
        return []

    values = sorted(nums)
    n = len(values)
    triplets: list[list[int]] = []

    for i in range(n - 2):
        # Since values is sorted, no later triplet can sum to zero.
        if values[i] > 0:
            break
        if i > 0 and values[i] == values[i - 1]:
            continue

        left, right = i + 1, n - 1
        while left < right:
            total = values[i] + values[left] + values[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                triplets.append([values[i], values[left], values[right]])
                left += 1
                right -= 1
                while left < right and values[left] == values[left - 1]:
                    left += 1
                while left < right and values[right] == values[right + 1]:
                    right -= 1

    return triplets


class TestThreeSum(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(
            three_sum([-1, 0, 1, 2, -1, -4]),
            [[-1, -1, 2], [-1, 0, 1]],
        )
        self.assertEqual(three_sum([0, 1, 1]), [])
        self.assertEqual(three_sum([0, 0, 0]), [[0, 0, 0]])

    def test_short_and_empty_inputs(self) -> None:
        self.assertEqual(three_sum([]), [])
        self.assertEqual(three_sum([0]), [])
        self.assertEqual(three_sum([-1, 1]), [])

    def test_duplicates_and_all_zeros(self) -> None:
        self.assertEqual(three_sum([0, 0, 0, 0, 0]), [[0, 0, 0]])
        self.assertEqual(
            three_sum([-2, 0, 0, 2, 2, -2, -2]),
            [[-2, 0, 2]],
        )

    def test_all_negative_and_all_positive(self) -> None:
        self.assertEqual(three_sum([-5, -4, -3, -2, -1]), [])
        self.assertEqual(three_sum([1, 2, 3, 4, 5]), [])

    def test_does_not_mutate_input(self) -> None:
        original = [2, -1, -1, 0, 1]
        _ = three_sum(original)
        self.assertEqual(original, [2, -1, -1, 0, 1])


if __name__ == "__main__":
    unittest.main()
