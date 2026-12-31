"""Stream of Characters (Reversed Suffix Trie).

Problem Statement:
    Design a `StreamChecker` class initialized with a list of `words` that
    supports `query(letter)` returning True if any non-empty suffix of the
    characters queried so far matches a word in `words`.

Complexity:
    Time: O(W) to build the reversed trie (total length W of `words`), and
          O(L) per `query` where L is the length of the longest word.
    Space: O(W + L) for the reversed trie and bounded character history buffer.
"""

from __future__ import annotations

from collections import deque
import unittest


class StreamChecker:
    """Checks whether any suffix of streamed characters matches a target word."""

    def __init__(self, words: list[str]) -> None:
        self._root: dict[str, dict] = {}
        self._end = "#"
        self._max_len = 0

        for word in words:
            if not word:
                continue
            self._max_len = max(self._max_len, len(word))
            node = self._root
            for ch in reversed(word):
                node = node.setdefault(ch, {})
            node[self._end] = {}

        self._stream: deque[str] = deque(maxlen=max(1, self._max_len))

    def query(self, letter: str) -> bool:
        """Append `letter` and return True if any suffix is in `words`."""
        self._stream.append(letter)
        if self._max_len == 0:
            return False

        node = self._root
        for ch in reversed(self._stream):
            if ch not in node:
                return False
            node = node[ch]
            if self._end in node:
                return True
        return False


class TestStreamChecker(unittest.TestCase):
    def test_standard_stream(self) -> None:
        checker = StreamChecker(["cd", "f", "kl"])
        results = [checker.query(ch) for ch in "abcdefghijkl"]
        expected = [
            False,
            False,
            False,
            True,   # "d" -> "cd"
            False,
            True,   # "f"
            False,
            False,
            False,
            False,
            False,
            True,   # "kl"
        ]
        self.assertEqual(results, expected)

    def test_overlapping_suffixes_and_empty_words(self) -> None:
        checker = StreamChecker(["ab", "bab", "a"])
        self.assertTrue(checker.query("a"))
        self.assertTrue(checker.query("b"))

        empty_checker = StreamChecker([])
        self.assertFalse(empty_checker.query("a"))


if __name__ == "__main__":
    unittest.main()
