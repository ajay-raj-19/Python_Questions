"""Design Add and Search Words Data Structure.

Problem Statement:
    Design a data structure (`WordDictionary`) that supports adding new words and
    finding whether a string matches any previously added word. A search query
    may contain the wildcard character `.`, which matches any single character.

Complexity:
    Time:
        - `add_word`: O(L) where L is the length of the word.
        - `search`: O(L) without wildcards; O(A^W * L) worst case with W wildcards
          and alphabet branching factor A.
    Space: O(total characters inserted across all words).
"""

from __future__ import annotations

import unittest


class _TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.is_end: bool = False


class WordDictionary:
    """Trie-based dictionary supporting single-character `.` wildcard searches."""

    def __init__(self) -> None:
        self._root = _TrieNode()

    def add_word(self, word: str) -> None:
        """Insert `word` into the dictionary."""
        node = self._root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = _TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        """Return True if `word` (with optional `.` wildcards) matches a stored word."""
        n = len(word)

        def dfs(index: int, node: _TrieNode) -> bool:
            for i in range(index, n):
                ch = word[i]
                if ch == ".":
                    return any(dfs(i + 1, child) for child in node.children.values())
                if ch not in node.children:
                    return False
                node = node.children[ch]
            return node.is_end

        return dfs(0, self._root)


class TestWordDictionary(unittest.TestCase):
    def test_standard_cases(self) -> None:
        wd = WordDictionary()
        for word in ("bad", "dad", "mad"):
            wd.add_word(word)

        self.assertFalse(wd.search("pad"))
        self.assertTrue(wd.search("bad"))
        self.assertTrue(wd.search(".ad"))
        self.assertTrue(wd.search("b.."))
        self.assertFalse(wd.search("b."))
        self.assertFalse(wd.search("b..."))

    def test_empty_dictionary_and_empty_word(self) -> None:
        wd = WordDictionary()
        self.assertFalse(wd.search(""))
        self.assertFalse(wd.search("a"))
        self.assertFalse(wd.search("."))

        wd.add_word("")
        self.assertTrue(wd.search(""))
        self.assertFalse(wd.search("."))

    def test_prefix_and_duplicate_insertions(self) -> None:
        wd = WordDictionary()
        wd.add_word("apple")
        wd.add_word("apple")
        self.assertFalse(wd.search("app"))
        self.assertTrue(wd.search("apple"))

        wd.add_word("app")
        self.assertTrue(wd.search("app"))
        self.assertTrue(wd.search("a.."))

    def test_all_wildcards_and_single_char(self) -> None:
        wd = WordDictionary()
        wd.add_word("a")
        self.assertTrue(wd.search("."))
        self.assertFalse(wd.search(".."))

        wd.add_word("cat")
        self.assertTrue(wd.search("..."))
        self.assertFalse(wd.search("...."))


if __name__ == "__main__":
    unittest.main()
