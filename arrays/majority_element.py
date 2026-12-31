"""Majority Element (Boyer-Moore Voting Algorithm).

Problem Statement:
    Given an array `nums` of size `n`, return the majority element (the element
    that appears strictly more than `floor(n / 2)` times).

Complexity:
    Time: O(n) where n is len(nums).
    Space: O(1) auxiliary space using Boyer-Moore cancellation voting.
"""

from __future__ import annotations

import unittest


def majority_element(nums: list[int]) -> int:
    """Return the strict majority element (> n / 2 occurrences) in `nums`."""
    if not nums:
        raise ValueError("nums must not be empty")

    candidate = nums[0]
    count = 0

    for num in nums:
        if count == 0:
            candidate = num
            count = 1
        elif num == candidate:
            count += 1
        else:
            count -= 1

    if nums.count(candidate) <= len(nums) // 2:
        raise ValueError("no majority element exists in nums")
    return candidate


class TestMajorityElement(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(majority_element([3, 2, 3]), 3)
        self.assertEqual(majority_element([2, 2, 1, 1, 1, 2, 2]), 2)

    def test_single_negative_and_invalid(self) -> None:
        self.assertEqual(majority_element([-1, -1, 2]), -1)
        self.assertEqual(majority_element([42]), 42)
        with self.assertRaises(ValueError):
            majority_element([])
        with self.assertRaises(ValueError):
            majority_element([1, 2, 3])


if __name__ == "__main__":
    unittest.main()
