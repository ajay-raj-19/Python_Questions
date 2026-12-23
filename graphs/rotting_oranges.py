"""Rotting Oranges (Multi-Source BFS).

Problem Statement:
    Given an `m x n` grid where `0` is an empty cell, `1` is a fresh orange, and
    `2` is a rotten orange, every minute any fresh orange adjacent (4-way) to a
    rotten orange becomes rotten. Return the minimum minutes until no fresh
    orange remains, or `-1` if impossible.

Complexity:
    Time: O(m * n) where m and n are the dimensions of `grid`.
    Space: O(m * n) in the worst case for the BFS queue.
"""

from __future__ import annotations

import unittest
from collections import deque


def oranges_rotting(grid: list[list[int]]) -> int:
    """Return the minimum minutes until all fresh oranges rot, or -1."""
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    queue: deque[tuple[int, int]] = deque()
    fresh = 0
    state = [row[:] for row in grid]

    for r in range(rows):
        for c in range(cols):
            if state[r][c] == 2:
                queue.append((r, c))
            elif state[r][c] == 1:
                fresh += 1

    if fresh == 0:
        return 0

    minutes = 0
    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

    while queue and fresh > 0:
        minutes += 1
        for _ in range(len(queue)):
            r, c = queue.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and state[nr][nc] == 1:
                    state[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))

    return minutes if fresh == 0 else -1


class TestRottingOranges(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]), 4)
        self.assertEqual(oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]), -1)

    def test_no_fresh_or_empty(self) -> None:
        self.assertEqual(oranges_rotting([[0, 2]]), 0)
        self.assertEqual(oranges_rotting([[0]]), 0)
        self.assertEqual(oranges_rotting([]), 0)

    def test_multiple_sources_and_isolated_fresh(self) -> None:
        self.assertEqual(oranges_rotting([[2, 1, 1, 1, 2]]), 2)
        self.assertEqual(oranges_rotting([[1]]), -1)


if __name__ == "__main__":
    unittest.main()
