"""Merge Intervals (Sort and Sweep).

Problem Statement:
    Given a list of closed intervals `intervals` where each interval is
    `[start, end]`, merge all overlapping intervals and return a list of
    non-overlapping intervals that cover all input intervals.

Complexity:
    Time: O(n log n) due to sorting, where n is the number of intervals.
    Space: O(n) for the sorted copy and merged output.
"""

from __future__ import annotations

import unittest


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Return a sorted list of merged non-overlapping intervals."""
    if not intervals:
        return []

    for start, end in intervals:
        if start > end:
            raise ValueError(f"Invalid interval [{start}, {end}]: start > end")

    sorted_intervals = sorted(intervals, key=lambda pair: (pair[0], pair[1]))
    merged: list[list[int]] = [[sorted_intervals[0][0], sorted_intervals[0][1]]]

    for start, end in sorted_intervals[1:]:
        if start <= merged[-1][1]:
            if end > merged[-1][1]:
                merged[-1][1] = end
        else:
            merged.append([start, end])

    return merged


class TestMergeIntervals(unittest.TestCase):
    def test_overlapping_and_disjoint(self) -> None:
        self.assertEqual(
            merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]),
            [[1, 6], [8, 10], [15, 18]],
        )

    def test_touching_endpoints(self) -> None:
        self.assertEqual(merge_intervals([[1, 4], [4, 5]]), [[1, 5]])

    def test_unsorted_and_nested(self) -> None:
        self.assertEqual(
            merge_intervals([[5, 10], [1, 12], [2, 4], [6, 7]]),
            [[1, 12]],
        )

    def test_empty_and_single_interval(self) -> None:
        self.assertEqual(merge_intervals([]), [])
        self.assertEqual(merge_intervals([[3, 7]]), [[3, 7]])

    def test_negative_and_duplicate_intervals(self) -> None:
        self.assertEqual(
            merge_intervals([[-10, -5], [-6, -1], [-10, -5], [0, 0], [0, 2]]),
            [[-10, -1], [0, 2]],
        )

    def test_does_not_mutate_input(self) -> None:
        original = [[1, 4], [2, 3]]
        result = merge_intervals(original)
        result[0][1] = 99
        self.assertEqual(original, [[1, 4], [2, 3]])

    def test_invalid_interval_raises(self) -> None:
        with self.assertRaises(ValueError):
            merge_intervals([[5, 2]])


if __name__ == "__main__":
    unittest.main()
