"""Find Median from Data Stream (Two Heaps).

Problem Statement:
    Design a data structure `MedianFinder` that supports adding integers from
    a data stream (`add_num`) and returning the median of all elements added
    so far (`find_median`). If the count is even, the median is the mean of
    the two middle values.

Complexity:
    Time: O(log n) for `add_num`, O(1) for `find_median`, where n is the
        number of elements added so far.
    Space: O(n) to store all elements across the two heaps.
"""

from __future__ import annotations

import heapq
import unittest


class MedianFinder:
    """Maintain the running median of a stream of numbers using two heaps."""

    def __init__(self) -> None:
        # Lower half stored negated to simulate a max-heap using heapq.
        self._low: list[int] = []
        # Upper half stored directly as a min-heap.
        self._high: list[int] = []

    def add_num(self, num: int) -> None:
        """Insert a number into the stream and rebalance the two heaps."""
        heapq.heappush(self._low, -num)
        heapq.heappush(self._high, -heapq.heappop(self._low))

        if len(self._high) > len(self._low):
            heapq.heappush(self._low, -heapq.heappop(self._high))

    def find_median(self) -> float:
        """Return the median of all elements added so far."""
        if not self._low:
            raise ValueError("Cannot compute median of an empty stream.")

        if len(self._low) > len(self._high):
            return float(-self._low[0])
        return (-self._low[0] + self._high[0]) / 2.0


class TestMedianFinder(unittest.TestCase):
    def test_standard_stream(self) -> None:
        mf = MedianFinder()
        mf.add_num(1)
        mf.add_num(2)
        self.assertEqual(mf.find_median(), 1.5)
        mf.add_num(3)
        self.assertEqual(mf.find_median(), 2.0)

    def test_empty_raises(self) -> None:
        mf = MedianFinder()
        with self.assertRaises(ValueError):
            mf.find_median()

    def test_single_and_duplicates(self) -> None:
        mf = MedianFinder()
        mf.add_num(42)
        self.assertEqual(mf.find_median(), 42.0)
        mf.add_num(42)
        self.assertEqual(mf.find_median(), 42.0)
        mf.add_num(42)
        self.assertEqual(mf.find_median(), 42.0)

    def test_negative_and_unsorted_stream(self) -> None:
        values = [5, -10, 0, -3, 8, -1, 4, 2]
        mf = MedianFinder()
        seen: list[int] = []
        for value in values:
            mf.add_num(value)
            seen.append(value)
            sorted_seen = sorted(seen)
            mid = len(sorted_seen) // 2
            if len(sorted_seen) % 2 == 1:
                expected = float(sorted_seen[mid])
            else:
                expected = (sorted_seen[mid - 1] + sorted_seen[mid]) / 2.0
            self.assertEqual(mf.find_median(), expected)

    def test_strictly_descending_stream(self) -> None:
        mf = MedianFinder()
        for value in (10, 7, 4, 1, -2):
            mf.add_num(value)
        self.assertEqual(mf.find_median(), 4.0)


if __name__ == "__main__":
    unittest.main()
