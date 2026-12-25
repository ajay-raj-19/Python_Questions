"""Permutation in String.

Problem Statement:
    Given two strings `s1` and `s2`, return True if `s2` contains a permutation
    of `s1` as a contiguous substring, or False otherwise.

Complexity:
    Time: O(n) where n = len(s2) using a fixed-size sliding window.
    Space: O(1) bounded by the 26 lowercase English letters.
"""

from __future__ import annotations

import unittest


def check_inclusion(s1: str, s2: str) -> bool:
    """Return True if any permutation of `s1` is a substring of `s2`."""
    if len(s1) > len(s2):
        return False
    if not s1:
        return True

    target = [0] * 26
    window = [0] * 26
    k = len(s1)

    for i in range(k):
        target[ord(s1[i]) - ord("a")] += 1
        window[ord(s2[i]) - ord("a")] += 1

    matches = sum(1 for i in range(26) if target[i] == window[i])
    if matches == 26:
        return True

    for right in range(k, len(s2)):
        in_idx = ord(s2[right]) - ord("a")
        out_idx = ord(s2[right - k]) - ord("a")

        window[in_idx] += 1
        if window[in_idx] == target[in_idx]:
            matches += 1
        elif window[in_idx] == target[in_idx] + 1:
            matches -= 1

        window[out_idx] -= 1
        if window[out_idx] == target[out_idx]:
            matches += 1
        elif window[out_idx] == target[out_idx] - 1:
            matches -= 1

        if matches == 26:
            return True

    return False


class TestCheckInclusion(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertTrue(check_inclusion("ab", "eidbaooo"))
        self.assertFalse(check_inclusion("ab", "eidboaoo"))
        self.assertTrue(check_inclusion("adc", "dcda"))

    def test_boundary_cases(self) -> None:
        self.assertTrue(check_inclusion("", "abc"))
        self.assertFalse(check_inclusion("abcd", "abc"))
        self.assertTrue(check_inclusion("a", "a"))
        self.assertFalse(check_inclusion("a", "b"))


if __name__ == "__main__":
    unittest.main()
