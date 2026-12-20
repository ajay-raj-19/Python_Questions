"""Word Ladder (Shortest Transformation Sequence via BFS).

Problem Statement:
    Given `begin_word`, `end_word`, and a dictionary `word_list`, return the
    number of words in the shortest transformation sequence from `begin_word`
    to `end_word` such that every adjacent pair differs by a single letter and
    every intermediate word (as well as `end_word`) exists in `word_list`.
    Return 0 if no such transformation sequence exists.

Complexity:
    Time: O(N * L^2), where N is the number of words in `word_list` and L is
          the word length (building generic wildcard pattern buckets and BFS).
    Space: O(N * L^2) for the pattern adjacency map, visited set, and queue.
"""

from __future__ import annotations

import unittest
from collections import defaultdict, deque


def ladder_length(begin_word: str, end_word: str, word_list: list[str]) -> int:
    """Return the length of the shortest transformation sequence, or 0."""
    if not begin_word or not end_word or len(begin_word) != len(end_word):
        return 0

    word_set = set(word_list)
    if end_word not in word_set:
        return 0
    if begin_word == end_word:
        return 1

    word_len = len(begin_word)
    buckets: dict[str, list[str]] = defaultdict(list)
    for word in word_set:
        if len(word) != word_len:
            continue
        for i in range(word_len):
            pattern = f"{word[:i]}*{word[i + 1:]}"
            buckets[pattern].append(word)

    queue: deque[tuple[str, int]] = deque([(begin_word, 1)])
    visited: set[str] = {begin_word}

    while queue:
        word, dist = queue.popleft()
        for i in range(word_len):
            pattern = f"{word[:i]}*{word[i + 1:]}"
            for neighbor in buckets.get(pattern, ()):
                if neighbor == end_word:
                    return dist + 1
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, dist + 1))
            # Clear bucket after first expansion to avoid re-scanning edges.
            buckets[pattern] = []

    return 0


class TestWordLadder(unittest.TestCase):
    def test_standard_shortest_path(self) -> None:
        self.assertEqual(
            ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]),
            5,
        )

    def test_end_word_missing(self) -> None:
        self.assertEqual(
            ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log"]),
            0,
        )

    def test_disconnected_dictionary(self) -> None:
        self.assertEqual(
            ladder_length("hit", "cog", ["hot", "xyz", "cog"]),
            0,
        )

    def test_direct_one_step_and_duplicates(self) -> None:
        self.assertEqual(ladder_length("a", "c", ["a", "b", "c", "c"]), 2)
        self.assertEqual(ladder_length("cat", "cot", ["cot", "cot"]), 2)

    def test_empty_and_mismatched_lengths(self) -> None:
        self.assertEqual(ladder_length("", "", []), 0)
        self.assertEqual(ladder_length("hit", "cog", []), 0)
        self.assertEqual(ladder_length("hit", "cogs", ["cogs"]), 0)

    def test_same_begin_and_end_word(self) -> None:
        self.assertEqual(ladder_length("hit", "hit", ["hit"]), 1)
        self.assertEqual(ladder_length("hit", "hit", ["hot"]), 0)


if __name__ == "__main__":
    unittest.main()
