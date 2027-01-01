"""Word Pattern.

Problem Statement:
    Given a `pattern` string and a space-separated string `s`, return True if
    `s` follows the exact same bijective pattern (one-to-one mapping between
    each pattern letter and each non-empty word in `s`).

Complexity:
    Time: O(n) where n is the length of `s`.
    Space: O(n) for the split words and bijection maps.
"""

from __future__ import annotations

import unittest


def word_pattern(pattern: str, s: str) -> bool:
    """Return True if words in `s` form a bijection with chars in `pattern`."""
    words = s.split(" ") if s else []
    if len(pattern) != len(words):
        return False

    char_to_word: dict[str, str] = {}
    word_to_char: dict[str, str] = {}

    for ch, word in zip(pattern, words):
        if char_to_word.get(ch, word) != word or word_to_char.get(word, ch) != ch:
            return False
        char_to_word[ch] = word
        word_to_char[word] = ch

    return True


class TestWordPattern(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertTrue(word_pattern("abba", "dog cat cat dog"))
        self.assertFalse(word_pattern("abba", "dog cat cat fish"))
        self.assertFalse(word_pattern("aaaa", "dog cat cat dog"))

    def test_non_bijective_and_length_mismatch(self) -> None:
        self.assertFalse(word_pattern("abba", "dog dog dog dog"))
        self.assertFalse(word_pattern("abc", "one two"))
        self.assertTrue(word_pattern("", ""))
        self.assertTrue(word_pattern("a", "solo"))


if __name__ == "__main__":
    unittest.main()
