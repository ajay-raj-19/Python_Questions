"""Group Anagrams (Character Frequency Key Hashing).

Problem Statement:
    Given a list of strings `strs`, group the anagrams together and return the
    groups in any order. Two strings are anagrams if they contain the exact
    same characters with the same multiplicities.

Complexity:
    Time: O(n * k), where n is the number of strings and k is the maximum
        string length (falls back to O(n * k log k) if arbitrary Unicode is
        used; this implementation handles general characters via a sorted
        frequency signature in O(n * (k + m log m)) where m is the number of
        distinct characters per string, and O(n * k) when the alphabet is
        bounded).
    Space: O(n * k) for the hash map keys and grouped output.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import unittest


def group_anagrams(strs: list[str]) -> list[list[str]]:
    """Group strings that are anagrams of each other."""
    if not strs:
        return []

    groups: dict[tuple[tuple[str, int], ...], list[str]] = defaultdict(list)
    for word in strs:
        # Sorted (char, count) signature handles empty strings, ASCII, and Unicode.
        key = tuple(sorted(Counter(word).items()))
        groups[key].append(word)

    return list(groups.values())


def _canonical(groups: list[list[str]]) -> list[list[str]]:
    """Normalize group order and member order for order-independent comparison."""
    return sorted(sorted(group) for group in groups)


class TestGroupAnagrams(unittest.TestCase):
    def test_standard_anagram_groups(self) -> None:
        strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
        expected = [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
        self.assertEqual(_canonical(group_anagrams(strs)), expected)

    def test_empty_input(self) -> None:
        self.assertEqual(group_anagrams([]), [])

    def test_single_string_and_empty_strings(self) -> None:
        self.assertEqual(group_anagrams(["solo"]), [["solo"]])
        self.assertEqual(group_anagrams([""]), [[""]])
        self.assertEqual(_canonical(group_anagrams(["", "", "a"])), [["", ""], ["a"]])

    def test_duplicates_and_no_anagrams(self) -> None:
        self.assertEqual(
            _canonical(group_anagrams(["ab", "ab", "cd", "ef"])),
            [["ab", "ab"], ["cd"], ["ef"]],
        )

    def test_case_sensitive_and_non_ascii(self) -> None:
        strs = ["Ab", "bA", "ab", "ba", "éà", "àé"]
        expected = [["Ab", "bA"], ["ab", "ba"], ["àé", "éà"]]
        self.assertEqual(_canonical(group_anagrams(strs)), expected)


if __name__ == "__main__":
    unittest.main()
