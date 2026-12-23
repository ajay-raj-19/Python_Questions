"""Isomorphic Strings.

Problem Statement:
    Given two strings `s` and `t`, determine if they are isomorphic. Two strings
    are isomorphic if the characters in `s` can be replaced to get `t` with a
    strict one-to-one (bijective) character mapping preserving order.

Complexity:
    Time: O(n) where n is the length of `s` and `t`.
    Space: O(min(n, k)) where k is the alphabet size for the two mapping dicts.
"""

from __future__ import annotations

import unittest


def is_isomorphic(s: str, t: str) -> bool:
    """Return True if `s` and `t` have a bijective character mapping."""
    if len(s) != len(t):
        return False

    s_to_t: dict[str, str] = {}
    t_to_s: dict[str, str] = {}

    for ch_s, ch_t in zip(s, t):
        if s_to_t.get(ch_s, ch_t) != ch_t or t_to_s.get(ch_t, ch_s) != ch_s:
            return False
        s_to_t[ch_s] = ch_t
        t_to_s[ch_t] = ch_s

    return True


class TestIsomorphicStrings(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertTrue(is_isomorphic("egg", "add"))
        self.assertFalse(is_isomorphic("foo", "bar"))
        self.assertTrue(is_isomorphic("paper", "title"))

    def test_many_to_one_rejected(self) -> None:
        self.assertFalse(is_isomorphic("ab", "aa"))
        self.assertFalse(is_isomorphic("badc", "baba"))

    def test_empty_and_mismatched_lengths(self) -> None:
        self.assertTrue(is_isomorphic("", ""))
        self.assertTrue(is_isomorphic("a", "z"))
        self.assertFalse(is_isomorphic("abc", "ab"))


if __name__ == "__main__":
    unittest.main()
