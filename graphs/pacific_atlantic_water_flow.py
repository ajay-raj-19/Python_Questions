"""Pacific Atlantic Water Flow.

Problem Statement:
    Given an `m x n` matrix of non-negative integer `heights` where the
    Pacific Ocean borders the top and left edges and the Atlantic Ocean borders
    the bottom and right edges, return a list of coordinates `[r, c]` from which
    rain water can flow to both oceans (flowing to equal or lower heights).

Complexity:
    Time: O(m * n) via reverse BFS/DFS from both ocean borders.
    Space: O(m * n) for the visited sets and traversal queues.
"""

from __future__ import annotations

from collections import deque
import unittest


def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    """Return coordinates `[r, c]` that can reach both Pacific and Atlantic."""
    if not heights or not heights[0]:
        return []

    rows, cols = len(heights), len(heights[0])
    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

    def bfs(starts: list[tuple[int, int]]) -> set[tuple[int, int]]:
        visited = set(starts)
        queue = deque(starts)
        while queue:
            r, c = queue.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and (nr, nc) not in visited
                    and heights[nr][nc] >= heights[r][c]
                ):
                    visited.add((nr, nc))
                    queue.append((nr, nc))
        return visited

    pacific_starts = [(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)]
    atlantic_starts = [(rows - 1, c) for c in range(cols)] + [
        (r, cols - 1) for r in range(rows)
    ]

    both = bfs(pacific_starts) & bfs(atlantic_starts)
    return [[r, c] for r, c in sorted(both)]


class TestPacificAtlantic(unittest.TestCase):
    def test_standard_grid(self) -> None:
        heights = [
            [1, 2, 2, 3, 5],
            [3, 2, 3, 4, 4],
            [2, 4, 5, 3, 1],
            [6, 7, 1, 4, 5],
            [5, 1, 1, 2, 4],
        ]
        expected = [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
        self.assertEqual(pacific_atlantic(heights), expected)

    def test_single_cell_flat_and_empty(self) -> None:
        self.assertEqual(pacific_atlantic([[1]]), [[0, 0]])
        self.assertEqual(pacific_atlantic([[2, 2], [2, 2]]), [[0, 0], [0, 1], [1, 0], [1, 1]])
        self.assertEqual(pacific_atlantic([]), [])


if __name__ == "__main__":
    unittest.main()
