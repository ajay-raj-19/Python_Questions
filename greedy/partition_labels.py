"""Partition Labels.

Problem Statement:
    Given a string `s`, partition it into as many parts as possible so that each
    letter appears in at most one part, and return a list of integers
    representing the sizes of these parts in order.

Complexity:
    Time: O(n) where n is len(s) (two linear passes).
    Space: O(k) where k is the number of distinct characters (at most 26).
"""

from __future__ import annotations

import unittest


def partition_labels(s: str) -> list[int]:
    """Return the sizes of maximum-count disjoint character partitions of `s`."""
    if not s:
        return []

    last_index = {ch: idx for idx, ch in enumerate(s)}
    sizes: list[int] = []
    start = 0
    end = 0

    for idx, ch in enumerate(s):
        end = max(end, last_index[ch])
        if idx == end:
            sizes.append(end - start + 1)
            start = idx + 1

    return sizes


class TestPartitionLabels(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(partition_labels("ababcbacadefegdehijhklij"), [9, 7, 8])
        self.assertEqual(partition_labels("eccbbbbdec"), [10])

    def test_all_unique_and_empty(self) -> None:
        self.assertEqual(partition_labels("abcd"), [1, 1, 1, 1])
        self.assertEqual(partition_labels("a"), [1])
        self.assertEqual(partition_labels(""), [])


if __name__ == "__main__":
    unittest.main()
