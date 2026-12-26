"""Hand of Straights.

Problem Statement:
    Given an integer array `hand` of card values and an integer `group_size`,
    return True if the cards can be rearranged into groups of `group_size`
    consecutive integers, or False otherwise.

Complexity:
    Time: O(n log n) where n is len(hand) due to sorting distinct card keys.
    Space: O(n) for the frequency counter.
"""

from __future__ import annotations

from collections import Counter
import unittest


def is_n_straight_hand(hand: list[int], group_size: int) -> bool:
    """Return True if `hand` can be partitioned into consecutive groups."""
    if group_size <= 0:
        return False
    if not hand:
        return True
    if len(hand) % group_size != 0:
        return False
    if group_size == 1:
        return True

    counts = Counter(hand)
    for start in sorted(counts):
        needed = counts[start]
        if needed == 0:
            continue
        for card in range(start, start + group_size):
            if counts[card] < needed:
                return False
            counts[card] -= needed

    return True


class TestHandOfStraights(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertTrue(is_n_straight_hand([1, 2, 3, 6, 2, 3, 4, 7, 8], 3))
        self.assertTrue(is_n_straight_hand([1, 2, 4, 5], 2))
        self.assertFalse(is_n_straight_hand([1, 2, 3, 4, 5], 4))
        self.assertFalse(is_n_straight_hand([1, 2, 4, 6], 2))

    def test_duplicates_and_boundaries(self) -> None:
        self.assertTrue(is_n_straight_hand([1, 1, 2, 2, 3, 3], 3))
        self.assertTrue(is_n_straight_hand([5, 1, 9], 1))
        self.assertTrue(is_n_straight_hand([], 3))
        self.assertFalse(is_n_straight_hand([1, 2], 0))


if __name__ == "__main__":
    unittest.main()
