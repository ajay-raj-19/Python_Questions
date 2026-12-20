"""Edit Distance (Levenshtein Distance via Dynamic Programming).

Problem Statement:
    Given two strings `word1` and `word2`, compute the minimum number of
    single-character operations (insert, delete, or replace) required to
    convert `word1` into `word2`.

Complexity:
    Time: O(m * n), where m = len(word1) and n = len(word2).
    Space: O(min(m, n)) using a rolling 1D DP array.
"""

from __future__ import annotations

import unittest


def min_distance(word1: str, word2: str) -> int:
    """Return the Levenshtein edit distance between `word1` and `word2`."""
    if len(word1) < len(word2):
        word1, word2 = word2, word1

    m, n = len(word1), len(word2)
    if n == 0:
        return m

    prev = list(range(n + 1))

    for i in range(1, m + 1):
        curr = [i] + [0] * n
        c1 = word1[i - 1]
        for j in range(1, n + 1):
            if c1 == word2[j - 1]:
                curr[j] = prev[j - 1]
            else:
                curr[j] = 1 + min(prev[j], curr[j - 1], prev[j - 1])
        prev = curr

    return prev[n]


class TestEditDistance(unittest.TestCase):
    def test_classic_examples(self) -> None:
        self.assertEqual(min_distance("horse", "ros"), 3)
        self.assertEqual(min_distance("intention", "execution"), 5)
        self.assertEqual(min_distance("kitten", "sitting"), 3)

    def test_empty_strings(self) -> None:
        self.assertEqual(min_distance("", ""), 0)
        self.assertEqual(min_distance("", "abc"), 3)
        self.assertEqual(min_distance("abc", ""), 3)

    def test_identical_and_single_char(self) -> None:
        self.assertEqual(min_distance("algorithm", "algorithm"), 0)
        self.assertEqual(min_distance("a", "a"), 0)
        self.assertEqual(min_distance("a", "b"), 1)

    def test_symmetry_and_duplicates(self) -> None:
        pairs = [("sunday", "saturday"), ("aaaa", "aa"), ("abc", "cba")]
        for a, b in pairs:
            self.assertEqual(min_distance(a, b), min_distance(b, a))
        self.assertEqual(min_distance("aaaa", "aa"), 2)
        self.assertEqual(min_distance("abc", "cba"), 2)

    def test_only_insertions_or_deletions(self) -> None:
        self.assertEqual(min_distance("ace", "abcde"), 2)
        self.assertEqual(min_distance("abcde", "ace"), 2)


if __name__ == "__main__":
    unittest.main()
