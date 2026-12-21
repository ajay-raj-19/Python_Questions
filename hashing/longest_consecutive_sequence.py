"""Longest Consecutive Sequence.

Problem Statement:
    Given an unsorted array of integers `nums`, return the length of the longest
    consecutive elements sequence. The algorithm must run in O(n) average time.

Complexity:
    Time: O(n) average time where n is the length of `nums` (each number is visited at most twice).
    Space: O(n) to store unique numbers in a hash set.
"""

from __future__ import annotations

import unittest


def longest_consecutive(nums: list[int]) -> int:
    """Return the length of the longest consecutive integer sequence in `nums`."""
    if not nums:
        return 0

    values = set(nums)
    best = 0

    for num in values:
        if num - 1 not in values:
            current = num
            length = 1
            while current + 1 in values:
                current += 1
                length += 1
            if length > best:
                best = length

    return best


class TestLongestConsecutive(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(longest_consecutive([100, 4, 200, 1, 3, 2]), 4)
        self.assertEqual(longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]), 9)

    def test_empty_and_single_element(self) -> None:
        self.assertEqual(longest_consecutive([]), 0)
        self.assertEqual(longest_consecutive([42]), 1)

    def test_duplicates_and_all_equal(self) -> None:
        self.assertEqual(longest_consecutive([1, 2, 0, 1]), 3)
        self.assertEqual(longest_consecutive([5, 5, 5, 5]), 1)

    def test_negative_values(self) -> None:
        self.assertEqual(longest_consecutive([-3, -2, -1, 0, 1, 10]), 5)
        self.assertEqual(longest_consecutive([-10, -20, -30]), 1)

    def test_reverse_sorted_and_disjoint(self) -> None:
        self.assertEqual(longest_consecutive([10, 9, 8, 7, 3, 2, 1]), 4)


if __name__ == "__main__":
    unittest.main()
