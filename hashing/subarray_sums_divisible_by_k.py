"""Subarray Sums Divisible by K.

Problem Statement:
    Given an integer array `nums` and an integer `k`, return the number of
    non-empty contiguous subarrays that have a sum divisible by `k`.

Complexity:
    Time: O(n) where n is len(nums) using prefix sum remainders.
    Space: O(min(n, |k|)) for the remainder frequency map.
"""

from __future__ import annotations

from collections import defaultdict
import unittest


def subarrays_div_by_k(nums: list[int], k: int) -> int:
    """Return the count of non-empty subarrays whose sum is divisible by `k`."""
    if k == 0:
        raise ValueError("k must be non-zero")

    mod = abs(k)
    remainder_counts: dict[int, int] = defaultdict(int)
    remainder_counts[0] = 1
    prefix_mod = 0
    total = 0

    for num in nums:
        prefix_mod = (prefix_mod + num) % mod
        total += remainder_counts[prefix_mod]
        remainder_counts[prefix_mod] += 1

    return total


class TestSubarraysDivByK(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(subarrays_div_by_k([4, 5, 0, -2, -3, 1], 5), 7)
        self.assertEqual(subarrays_div_by_k([5], 9), 0)

    def test_negatives_and_zeros(self) -> None:
        self.assertEqual(subarrays_div_by_k([-1, 2, 9], 2), 2)
        self.assertEqual(subarrays_div_by_k([0, 0, 0], 3), 6)
        self.assertEqual(subarrays_div_by_k([-5, 5], -5), 3)

    def test_empty_and_zero_k(self) -> None:
        self.assertEqual(subarrays_div_by_k([], 5), 0)
        with self.assertRaises(ValueError):
            subarrays_div_by_k([1, 2], 0)


if __name__ == "__main__":
    unittest.main()
