"""Non-Overlapping Intervals.

Problem Statement:
    Given an array of intervals where `intervals[i] = [start_i, end_i]`, return
    the minimum number of intervals you need to remove to make the rest of the
    intervals non-overlapping. Intervals that only touch at an endpoint (e.g.,
    `[1, 2]` and `[2, 3]`) are considered non-overlapping.

Complexity:
    Time: O(n log n) due to sorting intervals by their end time.
    Space: O(n) for the sorted copy of intervals (does not mutate input).
"""

from __future__ import annotations

import unittest


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    """Return the minimum number of intervals to remove to eliminate overlaps."""
    if not intervals:
        return 0

    ordered = sorted(intervals, key=lambda interval: (interval[1], interval[0]))
    removals = 0
    prev_end = ordered[0][1]

    for start, end in ordered[1:]:
        if start < prev_end:
            removals += 1
        else:
            prev_end = end

    return removals


class TestEraseOverlapIntervals(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]), 1)
        self.assertEqual(erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]), 2)
        self.assertEqual(erase_overlap_intervals([[1, 2], [2, 3]]), 0)

    def test_empty_and_single_interval(self) -> None:
        self.assertEqual(erase_overlap_intervals([]), 0)
        self.assertEqual(erase_overlap_intervals([[5, 10]]), 0)

    def test_negative_coordinates_and_unsorted(self) -> None:
        self.assertEqual(
            erase_overlap_intervals([[-10, -2], [-5, 0], [-2, 3], [3, 6]]),
            1,
        )
        self.assertEqual(
            erase_overlap_intervals([[1, 100], [11, 22], [1, 11], [2, 12]]),
            2,
        )

    def test_nested_intervals(self) -> None:
        self.assertEqual(erase_overlap_intervals([[0, 10], [1, 2], [2, 3], [3, 4]]), 1)

    def test_does_not_mutate_input(self) -> None:
        data = [[3, 4], [1, 2], [2, 3]]
        erase_overlap_intervals(data)
        self.assertEqual(data, [[3, 4], [1, 2], [2, 3]])


if __name__ == "__main__":
    unittest.main()
