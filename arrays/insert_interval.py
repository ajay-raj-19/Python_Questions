"""Insert Interval.

Problem Statement:
    Given a list of non-overlapping `intervals` sorted by start time and a
    `new_interval`, insert `new_interval` into `intervals` (merging overlapping
    intervals if necessary) and return the resulting sorted list.

Complexity:
    Time: O(n) where n is len(intervals).
    Space: O(n) for the output interval list.
"""

from __future__ import annotations

import unittest


def insert_interval(
    intervals: list[list[int]], new_interval: list[int]
) -> list[list[int]]:
    """Insert `new_interval` into sorted `intervals` and merge overlaps."""
    if len(new_interval) != 2:
        raise ValueError("new_interval must be a [start, end] pair")

    result: list[list[int]] = []
    start, end = new_interval
    idx = 0
    n = len(intervals)

    while idx < n and intervals[idx][1] < start:
        result.append(intervals[idx][:])
        idx += 1

    while idx < n and intervals[idx][0] <= end:
        start = min(start, intervals[idx][0])
        end = max(end, intervals[idx][1])
        idx += 1
    result.append([start, end])

    while idx < n:
        result.append(intervals[idx][:])
        idx += 1

    return result


class TestInsertInterval(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(insert_interval([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]])
        self.assertEqual(
            insert_interval([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]),
            [[1, 2], [3, 10], [12, 16]],
        )

    def test_edges_and_empty(self) -> None:
        self.assertEqual(insert_interval([], [5, 7]), [[5, 7]])
        self.assertEqual(insert_interval([[3, 5]], [0, 1]), [[0, 1], [3, 5]])
        self.assertEqual(insert_interval([[1, 2]], [4, 6]), [[1, 2], [4, 6]])
        self.assertEqual(insert_interval([[2, 4], [6, 8]], [1, 10]), [[1, 10]])


if __name__ == "__main__":
    unittest.main()
