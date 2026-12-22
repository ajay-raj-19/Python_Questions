"""Longest Repeating Character Replacement.

Problem Statement:
    Given an uppercase string `s` and an integer `k`, you can replace at most
    `k` characters in `s` with any uppercase English letter. Return the length
    of the longest substring containing the same letter after at most `k`
    replacements.

Complexity:
    Time: O(n) where n is len(s) using a sliding window.
    Space: O(1) bounded by the 26-letter alphabet frequency map.
"""

from __future__ import annotations

import unittest
from collections import defaultdict


def character_replacement(s: str, k: int) -> int:
    """Return the max length of a uniform substring with at most `k` changes."""
    if not s:
        return 0

    counts: dict[str, int] = defaultdict(int)
    left = 0
    max_freq = 0
    best = 0

    for right, ch in enumerate(s):
        counts[ch] += 1
        max_freq = max(max_freq, counts[ch])

        while (right - left + 1) - max_freq > k:
            counts[s[left]] -= 1
            left += 1

        best = max(best, right - left + 1)

    return best


class TestCharacterReplacement(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(character_replacement("ABAB", 2), 4)
        self.assertEqual(character_replacement("AABABBA", 1), 4)

    def test_zero_replacements_and_single_char(self) -> None:
        self.assertEqual(character_replacement("AAABBC", 0), 3)
        self.assertEqual(character_replacement("A", 2), 1)
        self.assertEqual(character_replacement("", 2), 0)

    def test_large_k(self) -> None:
        self.assertEqual(character_replacement("ABCDE", 10), 5)


if __name__ == "__main__":
    unittest.main()
