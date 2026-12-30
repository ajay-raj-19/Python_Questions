"""Reorganize String.

Problem Statement:
    Given a string `s`, rearrange its characters so that no two adjacent
    characters are identical. Return any valid rearrangement, or `""` if no
    such rearrangement exists.

Complexity:
    Time: O(n log k) where n = len(s) and k is the number of unique characters.
    Space: O(k) for the frequency counter and max-heap.
"""

from __future__ import annotations

from collections import Counter
import heapq
import unittest


def reorganize_string(s: str) -> str:
    """Return a rearrangement of `s` with no equal adjacent chars, or ''."""
    if len(s) <= 1:
        return s

    counts = Counter(s)
    max_heap: list[tuple[int, str]] = [(-cnt, ch) for ch, cnt in counts.items()]
    heapq.heapify(max_heap)

    if -max_heap[0][0] > (len(s) + 1) // 2:
        return ""

    result: list[str] = []
    prev_cnt, prev_ch = 0, ""

    while max_heap:
        neg_cnt, ch = heapq.heappop(max_heap)
        result.append(ch)
        if prev_cnt < 0:
            heapq.heappush(max_heap, (prev_cnt, prev_ch))
        prev_cnt = neg_cnt + 1
        prev_ch = ch

    return "".join(result) if len(result) == len(s) else ""


class TestReorganizeString(unittest.TestCase):
    def _assert_valid_reorg(self, original: str, reorganized: str) -> None:
        self.assertEqual(sorted(original), sorted(reorganized))
        for a, b in zip(reorganized, reorganized[1:]):
            self.assertNotEqual(a, b)

    def test_valid_rearrangements(self) -> None:
        self._assert_valid_reorg("aab", reorganize_string("aab"))
        self._assert_valid_reorg("vvvlo", reorganize_string("vvvlo"))
        self._assert_valid_reorg("aabbcc", reorganize_string("aabbcc"))

    def test_impossible_and_edge_cases(self) -> None:
        self.assertEqual(reorganize_string("aaab"), "")
        self.assertEqual(reorganize_string(""), "")
        self.assertEqual(reorganize_string("x"), "x")


if __name__ == "__main__":
    unittest.main()
