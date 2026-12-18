"""Implement Trie (Prefix Tree).

Problem Statement:
    Implement a Trie (prefix tree) data structure supporting:
      - `insert(word)`: inserts the string `word` into the trie.
      - `search(word)`: returns True if `word` is in the trie.
      - `starts_with(prefix)`: returns True if any inserted word starts with `prefix`.

Complexity:
    Time: O(m) per `insert`, `search`, and `starts_with`, where m is the word/prefix length.
    Space: O(total characters inserted across all unique paths).
"""

from __future__ import annotations

import unittest


class _TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.is_end: bool = False


class Trie:
    """Prefix tree supporting insert, exact search, and prefix lookup."""

    def __init__(self) -> None:
        self._root = _TrieNode()

    def _find_node(self, text: str) -> _TrieNode | None:
        node = self._root
        for ch in text:
            next_node = node.children.get(ch)
            if next_node is None:
                return None
            node = next_node
        return node

    def insert(self, word: str) -> None:
        """Insert `word` into the trie."""
        node = self._root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = _TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        """Return True if `word` was previously inserted."""
        node = self._find_node(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        """Return True if any inserted word begins with `prefix`."""
        return self._find_node(prefix) is not None


class TestTrie(unittest.TestCase):
    def test_insert_search_and_prefix(self) -> None:
        trie = Trie()
        trie.insert("apple")
        self.assertTrue(trie.search("apple"))
        self.assertFalse(trie.search("app"))
        self.assertTrue(trie.starts_with("app"))
        trie.insert("app")
        self.assertTrue(trie.search("app"))

    def test_empty_trie(self) -> None:
        trie = Trie()
        self.assertFalse(trie.search("a"))
        self.assertFalse(trie.search(""))
        self.assertFalse(trie.starts_with("a"))
        self.assertTrue(trie.starts_with(""))

    def test_empty_string_word(self) -> None:
        trie = Trie()
        trie.insert("")
        self.assertTrue(trie.search(""))
        self.assertTrue(trie.starts_with(""))
        self.assertFalse(trie.search("a"))

    def test_duplicate_inserts_and_shared_prefixes(self) -> None:
        trie = Trie()
        for word in ["car", "card", "care", "careful", "car"]:
            trie.insert(word)
        self.assertTrue(trie.search("car"))
        self.assertTrue(trie.search("card"))
        self.assertTrue(trie.search("care"))
        self.assertTrue(trie.search("careful"))
        self.assertFalse(trie.search("ca"))
        self.assertFalse(trie.search("careless"))
        self.assertTrue(trie.starts_with("caref"))

    def test_case_sensitivity_and_unicode(self) -> None:
        trie = Trie()
        trie.insert("Python")
        trie.insert("café")
        self.assertTrue(trie.search("Python"))
        self.assertFalse(trie.search("python"))
        self.assertTrue(trie.starts_with("caf"))
        self.assertTrue(trie.search("café"))


if __name__ == "__main__":
    unittest.main()
