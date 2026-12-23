"""Word Break.

Problem Statement:
    Given a string `s` and a dictionary of strings `word_dict`, return True if
    `s` can be segmented into a space-separated sequence of one or more
    dictionary words (words in `word_dict` may be reused multiple times).

Complexity:
    Time: O(n^2) where n is len(s), bounded by max word length in `word_dict`.
    Space: O(n + W) for the DP array and dictionary word set.
"""

from __future__ import annotations

import unittest


def word_break(s: str, word_dict: list[str]) -> bool:
    """Return True if `s` can be segmented into words from `word_dict`."""
    if not s:
        return True
    words = {w for w in word_dict if w}
    if not words:
        return False

    max_len = max(len(w) for w in words)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True

    for i in range(1, n + 1):
        start = max(0, i - max_len)
        for j in range(start, i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break

    return dp[n]


class TestWordBreak(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertTrue(word_break("leetcode", ["leet", "code"]))
        self.assertTrue(word_break("applepenapple", ["apple", "pen"]))
        self.assertFalse(word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]))

    def test_overlapping_prefixes(self) -> None:
        self.assertTrue(word_break("aaaaaaa", ["aaaa", "aaa"]))
        self.assertFalse(word_break("aaaaaaa", ["aaaa", "aa"]))

    def test_empty_inputs(self) -> None:
        self.assertTrue(word_break("", ["a"]))
        self.assertFalse(word_break("a", []))
        self.assertFalse(word_break("a", [""]))


if __name__ == "__main__":
    unittest.main()
