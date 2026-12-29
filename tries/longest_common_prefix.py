"""Longest Common Prefix (Trie Approach).

Problem Statement:
    Given a list of strings `strs`, find the longest common prefix string
    shared by all strings in `strs`. Return `""` if there is no common prefix.

Complexity:
    Time: O(S) where S is the sum of characters across all strings.
    Space: O(L) where L is the length of the first word stored in the trie path.
"""

from __future__ import annotations

import unittest


def longest_common_prefix(strs: list[str]) -> str:
    """Return the longest common prefix shared by every string in `strs`."""
    if not strs or "" in strs:
        return ""
    if len(strs) == 1:
        return strs[0]

    # Build a single-chain trie from the shortest word, then walk until divergence.
    shortest = min(strs, key=len)
    root: dict[str, dict] = {}
    node = root
    for ch in shortest:
        node[ch] = {}
        node = node[ch]

    max_len = len(shortest)
    for word in strs:
        node = root
        matched = 0
        while matched < max_len and word[matched] in node:
            node = node[word[matched]]
            matched += 1
        max_len = matched
        if max_len == 0:
            return ""

    return shortest[:max_len]


class TestLongestCommonPrefix(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(longest_common_prefix(["flower", "flow", "flight"]), "fl")
        self.assertEqual(longest_common_prefix(["dog", "racecar", "car"]), "")

    def test_edge_cases(self) -> None:
        self.assertEqual(longest_common_prefix([]), "")
        self.assertEqual(longest_common_prefix(["alone"]), "alone")
        self.assertEqual(longest_common_prefix(["prefix", ""]), "")
        self.assertEqual(longest_common_prefix(["same", "same", "same"]), "same")


if __name__ == "__main__":
    unittest.main()
