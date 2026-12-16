"""Longest Substring Without Repeating Characters.

Problem Statement:
    Given a string `s`, find the length of the longest contiguous substring
    that contains no duplicate characters.

Complexity:
    Time: O(n) where n is the length of `s`.
    Space: O(min(n, m)) where m is the size of the character set.
"""

from __future__ import annotations

import unittest


def length_of_longest_substring(s: str) -> int:
    """Return the length of the longest substring without repeating characters."""
    last_seen: dict[str, int] = {}
    left = 0
    best = 0

    for right, char in enumerate(s):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)

    return best


class TestLengthOfLongestSubstring(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(length_of_longest_substring("abcabcbb"), 3)
        self.assertEqual(length_of_longest_substring("pwwkew"), 3)
        self.assertEqual(length_of_longest_substring("dvdf"), 3)

    def test_all_identical_characters(self) -> None:
        self.assertEqual(length_of_longest_substring("bbbbb"), 1)

    def test_all_unique_characters(self) -> None:
        self.assertEqual(length_of_longest_substring("abcdef"), 6)

    def test_empty_and_single_character(self) -> None:
        self.assertEqual(length_of_longest_substring(""), 0)
        self.assertEqual(length_of_longest_substring("a"), 1)

    def test_spaces_and_symbols(self) -> None:
        self.assertEqual(length_of_longest_substring("a b!a!"), 4)


if __name__ == "__main__":
    unittest.main()
