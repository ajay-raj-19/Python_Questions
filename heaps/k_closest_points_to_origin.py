"""K Closest Points to Origin.

Problem Statement:
    Given an array of `points` where `points[i] = [xi, yi]` represents a point
    on the X-Y plane and an integer `k`, return the `k` closest points to the
    origin `(0, 0)` based on Euclidean distance.

Complexity:
    Time: O(n log k) where n is len(points) using a bounded max-heap of size `k`.
    Space: O(k) for the heap.
"""

from __future__ import annotations

import heapq
import unittest


def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    """Return the `k` closest points to `(0, 0)`."""
    if k < 0:
        raise ValueError("k must be non-negative")
    if k == 0 or not points:
        return []
    if k >= len(points):
        return [p[:] for p in points]

    max_heap: list[tuple[int, int, list[int]]] = []
    for idx, point in enumerate(points):
        dist_sq = point[0] * point[0] + point[1] * point[1]
        entry = (-dist_sq, idx, point)
        if len(max_heap) < k:
            heapq.heappush(max_heap, entry)
        elif -dist_sq > max_heap[0][0]:
            heapq.heapreplace(max_heap, entry)

    return [item[2][:] for item in max_heap]


class TestKClosest(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(k_closest([[1, 3], [-2, 2]], 1), [[-2, 2]])
        got = sorted(k_closest([[3, 3], [5, -1], [-2, 4]], 2))
        self.assertEqual(got, sorted([[3, 3], [-2, 4]]))

    def test_boundaries(self) -> None:
        self.assertEqual(k_closest([], 2), [])
        self.assertEqual(k_closest([[1, 2]], 0), [])
        self.assertEqual(sorted(k_closest([[1, 2], [0, 0]], 5)), [[0, 0], [1, 2]])
        with self.assertRaises(ValueError):
            k_closest([[1, 1]], -1)


if __name__ == "__main__":
    unittest.main()
