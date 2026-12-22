"""Longest Common Subsequence.

Problem Statement:
    Given two strings `text1` and `text2`, return the length of their longest
    common subsequence. A subsequence is formed by deleting zero or more
    characters without changing the relative order of the remaining characters.

Complexity:
    Time: O(m * n) where m = len(text1) and n = len(text2).
    Space: O(min(m, n)) using a 1D rolling DP array.
"""

from __future__ import annotations

import unittest


def longest_common_subsequence(text1: str, text2: str) -> int:
    """Return the length of the longest common subsequence of `text1` and `text2`."""
    if not text1 or not text2:
        return 0

    if len(text1) < len(text2):
        text1, text2 = text2, text1

    prev = [0] * (len(text2) + 1)
    for ch1 in text1:
        curr = [0] * (len(text2) + 1)
        for j, ch2 in enumerate(text2, start=1):
            if ch1 == ch2:
                curr[j] = prev[j - 1] + 1
            else:
                curr[j] = max(prev[j], curr[j - 1])
        prev = curr

    return prev[-1]


class TestLongestCommonSubsequence(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(longest_common_subsequence("abcde", "ace"), 3)
        self.assertEqual(longest_common_subsequence("abc", "abc"), 3)
        self.assertEqual(longest_common_subsequence("abc", "def"), 0)

    def test_repeated_and_interleaved_characters(self) -> None:
        self.assertEqual(longest_common_subsequence("bl", "yby"), 1)
        self.assertEqual(longest_common_subsequence("oxcpqrsvwf", "shmtulqrypy"), 2)
        self.assertEqual(longest_common_subsequence("aaaa", "aa"), 2)

    def test_empty_strings(self) -> None:
        self.assertEqual(longest_common_subsequence("", "abc"), 0)
        self.assertEqual(longest_common_subsequence("abc", ""), 0)
        self.assertEqual(longest_common_subsequence("", ""), 0)


if __name__ == "__main__":
    unittest.main()
