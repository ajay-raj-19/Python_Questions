"""Last Stone Weight.

Problem Statement:
    Given an array of positive integer `stones` weights, repeatedly smash the
    two heaviest stones `y >= x` together: if `x == y`, both are destroyed; if
    `x != y`, the remaining stone has weight `y - x`. Return the weight of the
    last remaining stone, or `0` if no stones remain.

Complexity:
    Time: O(n log n) where n is len(stones) using a max-heap.
    Space: O(n) for the heap.
"""

from __future__ import annotations

import heapq
import unittest


def last_stone_weight(stones: list[int]) -> int:
    """Return the final remaining stone weight after smashing heaviest pairs."""
    if not stones:
        return 0

    max_heap = [-w for w in stones]
    heapq.heapify(max_heap)

    while len(max_heap) > 1:
        heaviest = -heapq.heappop(max_heap)
        second = -heapq.heappop(max_heap)
        if heaviest != second:
            heapq.heappush(max_heap, -(heaviest - second))

    return -max_heap[0] if max_heap else 0


class TestLastStoneWeight(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(last_stone_weight([2, 7, 4, 1, 8, 1]), 1)
        self.assertEqual(last_stone_weight([1]), 1)

    def test_all_destroyed_and_empty(self) -> None:
        self.assertEqual(last_stone_weight([3, 3]), 0)
        self.assertEqual(last_stone_weight([10, 4, 2, 10]), 2)
        self.assertEqual(last_stone_weight([]), 0)


if __name__ == "__main__":
    unittest.main()
