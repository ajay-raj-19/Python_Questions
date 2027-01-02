"""Minimum Number of Arrows to Burst Balloons.

Problem Statement:
    Given horizontal balloon intervals `points` where `points[i] = [x_start, x_end]`,
    an arrow shot vertically at coordinate `x` bursts every balloon with
    `x_start <= x <= x_end`. Return the minimum number of arrows required to
    burst all balloons.

Complexity:
    Time: O(n log n) due to sorting intervals by their ending coordinate.
    Space: O(n) for the sorted copy of `points`.
"""

from __future__ import annotations

import unittest


def find_min_arrow_shots(points: list[list[int]]) -> int:
    """Return the minimum arrows needed to pierce all `[start, end]` balloons."""
    if not points:
        return 0

    sorted_points = sorted(points, key=lambda interval: interval[1])
    arrows = 1
    arrow_x = sorted_points[0][1]

    for start, end in sorted_points[1:]:
        if start > arrow_x:
            arrows += 1
            arrow_x = end

    return arrows


class TestMinArrowShots(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(
            find_min_arrow_shots([[10, 16], [2, 8], [1, 6], [7, 12]]),
            2,
        )
        self.assertEqual(
            find_min_arrow_shots([[1, 2], [3, 4], [5, 6], [7, 8]]),
            4,
        )
        self.assertEqual(
            find_min_arrow_shots([[1, 2], [2, 3], [3, 4], [4, 5]]),
            2,
        )

    def test_edges_and_empty(self) -> None:
        self.assertEqual(find_min_arrow_shots([]), 0)
        self.assertEqual(find_min_arrow_shots([[1, 5]]), 1)
        self.assertEqual(find_min_arrow_shots([[-10, -1], [-5, 5], [0, 2]]), 2)
        self.assertEqual(find_min_arrow_shots([[-10, 1], [-5, 5], [0, 2]]), 1)


if __name__ == "__main__":
    unittest.main()
