"""Palindrome Partitioning.

Problem Statement:
    Given a string `s`, partition `s` such that every substring of the
    partition is a palindrome. Return all possible palindrome partitionings of `s`.

Complexity:
    Time: O(n * 2^n) in the worst case (e.g. all identical characters).
    Space: O(n^2) for the palindrome DP table plus recursion stack.
"""

from __future__ import annotations

import unittest


def partition(s: str) -> list[list[str]]:
    """Return all partitions of `s` into palindromic substrings."""
    if not s:
        return [[]]

    n = len(s)
    is_pal = [[False] * n for _ in range(n)]
    for end in range(n):
        for start in range(end + 1):
            if s[start] == s[end] and (end - start <= 2 or is_pal[start + 1][end - 1]):
                is_pal[start][end] = True

    results: list[list[str]] = []
    path: list[str] = []

    def backtrack(start: int) -> None:
        if start == n:
            results.append(path.copy())
            return
        for end in range(start, n):
            if is_pal[start][end]:
                path.append(s[start : end + 1])
                backtrack(end + 1)
                path.pop()

    backtrack(0)
    return results


class TestPalindromePartitioning(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(sorted(partition("aab")), sorted([["a", "a", "b"], ["aa", "b"]]))
        self.assertEqual(partition("a"), [["a"]])

    def test_all_same_and_empty(self) -> None:
        self.assertEqual(len(partition("aaa")), 4)
        self.assertEqual(partition(""), [[]])


if __name__ == "__main__":
    unittest.main()
