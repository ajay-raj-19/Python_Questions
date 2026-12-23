"""Palindromic Substrings.

Problem Statement:
    Given a string `s`, return the total number of palindromic substrings in
    `s`. Substrings with different start or end indices are counted separately
    even if they consist of the same characters.

Complexity:
    Time: O(n^2) where n is len(s) by expanding around every center.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def count_substrings(s: str) -> int:
    """Return the number of palindromic substrings in `s`."""
    if not s:
        return 0

    n = len(s)
    total = 0

    def expand(left: int, right: int) -> int:
        count = 0
        while left >= 0 and right < n and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
        return count

    for center in range(n):
        total += expand(center, center)
        total += expand(center, center + 1)

    return total


class TestPalindromicSubstrings(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(count_substrings("abc"), 3)
        self.assertEqual(count_substrings("aaa"), 6)
        self.assertEqual(count_substrings("abba"), 6)

    def test_empty_and_single_char(self) -> None:
        self.assertEqual(count_substrings(""), 0)
        self.assertEqual(count_substrings("x"), 1)

    def test_mixed_palindromes(self) -> None:
        self.assertEqual(count_substrings("racecar"), 10)


if __name__ == "__main__":
    unittest.main()
