"""Short Encoding of Words (Reversed Suffix Trie).

Problem Statement:
    Given an array of `words`, return the length of the shortest reference
    string `s` ending with `'#'` such that every word in `words` is a
    substring ending right before a `'#'` in `s`.

Complexity:
    Time: O(W) where W is the total number of characters across all `words`.
    Space: O(W) for the reversed trie nodes.
"""

from __future__ import annotations

import unittest


def minimum_length_encoding(words: list[str]) -> int:
    """Return the minimum length of a `#`-delimited suffix encoding of `words`."""
    unique_words = [w for w in set(words) if w]
    if not unique_words:
        return 0

    root: dict[str, dict] = {}
    leaf_nodes: list[tuple[dict[str, dict], int]] = []

    for word in unique_words:
        node = root
        for ch in reversed(word):
            node = node.setdefault(ch, {})
        leaf_nodes.append((node, len(word)))

    return sum(length + 1 for node, length in leaf_nodes if not node)


class TestShortEncoding(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(minimum_length_encoding(["time", "me", "bell"]), 10)
        self.assertEqual(minimum_length_encoding(["t"]), 2)

    def test_duplicates_and_nested_suffixes(self) -> None:
        self.assertEqual(minimum_length_encoding(["me", "time", "me"]), 5)
        self.assertEqual(minimum_length_encoding(["a", "ba", "cba"]), 4)
        self.assertEqual(minimum_length_encoding([]), 0)


if __name__ == "__main__":
    unittest.main()
