"""Number of Islands.

Problem Statement:
    Given an m x n 2D binary grid representing a map of '1's (land) and
    '0's (water), return the number of islands. An island is surrounded by
    water and is formed by connecting adjacent lands horizontally or vertically.

Complexity:
    Time: O(m * n) where m is the number of rows and n is the number of columns.
    Space: O(m * n) for the visited matrix and BFS queue in the worst case.
"""

from __future__ import annotations

from collections import deque
import unittest


def num_islands(grid: list[list[str]]) -> int:
    """Count connected components of '1's in a 2D grid without mutating input."""
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    islands = 0
    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

    for start_r in range(rows):
        for start_c in range(cols):
            if grid[start_r][start_c] != "1" or visited[start_r][start_c]:
                continue

            islands += 1
            visited[start_r][start_c] = True
            queue: deque[tuple[int, int]] = deque([(start_r, start_c)])
            while queue:
                row, col = queue.popleft()
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and not visited[nr][nc]
                        and grid[nr][nc] == "1"
                    ):
                        visited[nr][nc] = True
                        queue.append((nr, nc))

    return islands


class TestNumIslands(unittest.TestCase):
    def test_single_island(self) -> None:
        grid = [
            ["1", "1", "1", "1", "0"],
            ["1", "1", "0", "1", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "0", "0", "0"],
        ]
        self.assertEqual(num_islands(grid), 1)

    def test_multiple_islands(self) -> None:
        grid = [
            ["1", "1", "0", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "0", "1", "1"],
        ]
        self.assertEqual(num_islands(grid), 3)

    def test_all_water_and_all_land(self) -> None:
        self.assertEqual(num_islands([["0", "0"], ["0", "0"]]), 0)
        self.assertEqual(num_islands([["1", "1"], ["1", "1"]]), 1)

    def test_empty_and_single_cell(self) -> None:
        self.assertEqual(num_islands([]), 0)
        self.assertEqual(num_islands([[]]), 0)
        self.assertEqual(num_islands([["1"]]), 1)
        self.assertEqual(num_islands([["0"]]), 0)


if __name__ == "__main__":
    unittest.main()
