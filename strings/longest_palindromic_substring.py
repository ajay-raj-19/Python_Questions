"""Longest Palindromic Substring (Expand Around Center).

Problem Statement:
    Given a string `s`, return the longest contiguous substring of `s`
    that reads the same forward and backward. If multiple palindromic
    substrings share the maximum length, return any one of them (this
    implementation returns the first one encountered).

Complexity:
    Time: O(n^2) where n is the length of `s`.
    Space: O(1) auxiliary space (excluding the returned substring).
"""

from __future__ import annotations

import unittest


def longest_palindromic_substring(s: str) -> str:
    """Return the longest palindromic substring in `s`."""
    if len(s) < 2:
        return s

    best_start = 0
    best_len = 1

    def expand(left: int, right: int) -> tuple[int, int]:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return left + 1, right - left - 1

    for i in range(len(s)):
        # Odd-length palindrome centered at i.
        start, length = expand(i, i)
        if length > best_len:
            best_start, best_len = start, length

        # Even-length palindrome centered between i and i + 1.
        start, length = expand(i, i + 1)
        if length > best_len:
            best_start, best_len = start, length

    return s[best_start : best_start + best_len]


class TestLongestPalindromicSubstring(unittest.TestCase):
    def test_empty_and_single_char(self) -> None:
        self.assertEqual(longest_palindromic_substring(""), "")
        self.assertEqual(longest_palindromic_substring("a"), "a")

    def test_odd_length_palindrome(self) -> None:
        result = longest_palindromic_substring("babad")
        self.assertIn(result, {"bab", "aba"})
        self.assertEqual(longest_palindromic_substring("racecar"), "racecar")

    def test_even_length_palindrome(self) -> None:
        self.assertEqual(longest_palindromic_substring("cbbd"), "bb")
        self.assertEqual(longest_palindromic_substring("abccba"), "abccba")

    def test_no_long_palindrome(self) -> None:
        result = longest_palindromic_substring("abcd")
        self.assertEqual(len(result), 1)
        self.assertIn(result, set("abcd"))

    def test_all_identical_chars(self) -> None:
        self.assertEqual(longest_palindromic_substring("aaaaa"), "aaaaa")
        self.assertEqual(longest_palindromic_substring("aaaa"), "aaaa")

    def test_palindrome_at_edges(self) -> None:
        self.assertEqual(longest_palindromic_substring("bananaxyz"), "anana")
        self.assertEqual(longest_palindromic_substring("xyzabcdcba"), "abcdcba")

    def test_case_and_symbols(self) -> None:
        self.assertEqual(longest_palindromic_substring("A-b-A!"), "A-b-A")
        self.assertEqual(longest_palindromic_substring("Aa"), "A")


if __name__ == "__main__":
    unittest.main()
