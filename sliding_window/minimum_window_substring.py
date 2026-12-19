"""Minimum Window Substring (Variable-Size Sliding Window).

Problem Statement:
    Given two strings `s` and `t`, return the shortest contiguous substring
    of `s` that contains every character of `t` including duplicates. If no
    such substring exists, return the empty string `""`.

Complexity:
    Time: O(|s| + |t|), since both window pointers advance across `s` at most
        once and counting `t` is linear in |t|.
    Space: O(|s| + |t|) in the worst case for the character frequency maps
        (bounded by the alphabet size).
"""

from __future__ import annotations

from collections import Counter
import unittest


def min_window(s: str, t: str) -> str:
    """Return the minimum window in `s` covering all characters of `t`."""
    if not s or not t or len(t) > len(s):
        return ""

    need = Counter(t)
    required = len(need)
    window: dict[str, int] = {}
    formed = 0

    best_len = len(s) + 1
    best_left = 0
    left = 0

    for right, ch in enumerate(s):
        if ch in need:
            window[ch] = window.get(ch, 0) + 1
            if window[ch] == need[ch]:
                formed += 1

        while formed == required:
            current_len = right - left + 1
            if current_len < best_len:
                best_len = current_len
                best_left = left

            left_ch = s[left]
            if left_ch in need:
                window[left_ch] -= 1
                if window[left_ch] < need[left_ch]:
                    formed -= 1
            left += 1

    if best_len > len(s):
        return ""
    return s[best_left : best_left + best_len]


class TestMinWindow(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(min_window("ADOBECODEBANC", "ABC"), "BANC")
        self.assertEqual(min_window("a", "a"), "a")
        self.assertEqual(min_window("a", "aa"), "")

    def test_empty_and_longer_target(self) -> None:
        self.assertEqual(min_window("", "a"), "")
        self.assertEqual(min_window("abc", ""), "")
        self.assertEqual(min_window("", ""), "")
        self.assertEqual(min_window("ab", "abc"), "")

    def test_duplicates_in_target_and_source(self) -> None:
        self.assertEqual(min_window("AAABBC", "AAB"), "AAB")
        self.assertEqual(min_window("bbaa", "aba"), "baa")
        self.assertEqual(min_window("abca", "aa"), "abca")

    def test_no_valid_window(self) -> None:
        self.assertEqual(min_window("abcdef", "xyz"), "")
        self.assertEqual(min_window("abc", "ABC"), "")

    def test_window_at_start_and_end(self) -> None:
        self.assertEqual(min_window("ABCXYZ", "ABC"), "ABC")
        self.assertEqual(min_window("XYZABC", "ABC"), "ABC")


if __name__ == "__main__":
    unittest.main()
