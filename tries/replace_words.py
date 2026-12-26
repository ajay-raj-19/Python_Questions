"""Replace Words (Trie Prefix Replacement).

Problem Statement:
    Given a `dictionary` of root words and a space-separated `sentence`,
    replace every word in the sentence with the shortest root in `dictionary`
    that is a prefix of that word, or keep the original word if no root matches.

Complexity:
    Time: O(D + S) where D is total characters in `dictionary` and S is len(sentence).
    Space: O(D + S) for the prefix trie and output sentence.
"""

from __future__ import annotations

import unittest


def replace_words(dictionary: list[str], sentence: str) -> str:
    """Replace words in `sentence` with their shortest matching root prefix."""
    if not sentence or not dictionary:
        return sentence

    root_trie: dict[str, dict] = {}
    end_marker = "#"

    for root in dictionary:
        if not root:
            continue
        node = root_trie
        for ch in root:
            if end_marker in node:
                break
            node = node.setdefault(ch, {})
        else:
            node[end_marker] = {}

    def shortest_root(word: str) -> str:
        node = root_trie
        for idx, ch in enumerate(word):
            if end_marker in node:
                return word[:idx]
            if ch not in node:
                return word
            node = node[ch]
        return word

    return " ".join(shortest_root(word) for word in sentence.split(" "))


class TestReplaceWords(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(
            replace_words(["cat", "bat", "rat"], "the cattle was rattled by the battery"),
            "the cat was rat by the bat",
        )
        self.assertEqual(
            replace_words(["a", "b", "c"], "aadsfasf absbs bbab cadsfafs"),
            "a a b c",
        )

    def test_shortest_prefix_chosen(self) -> None:
        self.assertEqual(
            replace_words(["catt", "cat", "ca"], "cattle catalog"),
            "ca ca",
        )

    def test_empty_inputs(self) -> None:
        self.assertEqual(replace_words([], "hello world"), "hello world")
        self.assertEqual(replace_words(["cat"], ""), "")


if __name__ == "__main__":
    unittest.main()
