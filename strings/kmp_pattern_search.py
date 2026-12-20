"""Knuth-Morris-Pratt (KMP) Pattern Search.

Problem Statement:
    Given strings `text` and `pattern`, find all starting indices where
    `pattern` occurs inside `text` (including overlapping occurrences)
    using the Knuth-Morris-Pratt algorithm. The algorithm precomputes the
    longest proper prefix-suffix (LPS) array for `pattern` to avoid
    re-examining characters in `text`.

Complexity:
    Time: O(n + m), where n = len(text) and m = len(pattern).
    Space: O(m) for the LPS array (excluding output indices).
"""

from __future__ import annotations

import unittest


def build_lps(pattern: str) -> list[int]:
    """Compute the longest proper prefix-suffix (LPS) array for `pattern`."""
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1

    return lps


def kmp_search(text: str, pattern: str) -> list[int]:
    """Return all starting indices of `pattern` in `text` (overlapping allowed)."""
    if pattern == "":
        return list(range(len(text) + 1))
    if len(pattern) > len(text):
        return []

    lps = build_lps(pattern)
    matches: list[int] = []
    i = 0  # index in text
    j = 0  # index in pattern

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                matches.append(i - j)
                j = lps[j - 1]
        elif j > 0:
            j = lps[j - 1]
        else:
            i += 1

    return matches


class TestKmpPatternSearch(unittest.TestCase):
    def test_build_lps(self) -> None:
        self.assertEqual(build_lps(""), [])
        self.assertEqual(build_lps("a"), [0])
        self.assertEqual(build_lps("ababc"), [0, 0, 1, 2, 0])
        self.assertEqual(build_lps("aabaaac"), [0, 1, 0, 1, 2, 2, 0])
        self.assertEqual(build_lps("aaaa"), [0, 1, 2, 3])

    def test_multiple_and_overlapping_matches(self) -> None:
        self.assertEqual(kmp_search("ababcabcabababd", "ababd"), [10])
        self.assertEqual(kmp_search("aaaaa", "aa"), [0, 1, 2, 3])
        self.assertEqual(kmp_search("abababa", "aba"), [0, 2, 4])

    def test_no_match_and_pattern_longer_than_text(self) -> None:
        self.assertEqual(kmp_search("abcdef", "gh"), [])
        self.assertEqual(kmp_search("abc", "abcd"), [])

    def test_empty_inputs(self) -> None:
        self.assertEqual(kmp_search("", ""), [0])
        self.assertEqual(kmp_search("abc", ""), [0, 1, 2, 3])
        self.assertEqual(kmp_search("", "a"), [])

    def test_single_character_and_full_match(self) -> None:
        self.assertEqual(kmp_search("a", "a"), [0])
        self.assertEqual(kmp_search("a", "b"), [])
        self.assertEqual(kmp_search("hello", "hello"), [0])

    def test_unicode_and_punctuation(self) -> None:
        self.assertEqual(kmp_search("a-b-a-b-a", "a-b-a"), [0, 4])


if __name__ == "__main__":
    unittest.main()
