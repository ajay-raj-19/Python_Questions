"""Word Search.

Problem Statement:
    Given an `m x n` grid of characters `board` and a string `word`, return
    True if `word` exists in the grid via horizontally or vertically adjacent
    cells without reusing any cell in the same path.

Complexity:
    Time: O(M * N * 3^L) where M x N is the board size and L = len(word).
    Space: O(L) for the DFS recursion stack (in-place visited marking).
"""

from __future__ import annotations

import unittest


def exist(board: list[list[str]], word: str) -> bool:
    """Return True if `word` can be formed in `board` via adjacent cells."""
    if not word:
        return True
    if not board or not board[0]:
        return False

    rows, cols = len(board), len(board[0])
    if len(word) > rows * cols:
        return False

    def dfs(r: int, c: int, idx: int) -> bool:
        if board[r][c] != word[idx]:
            return False
        if idx == len(word) - 1:
            return True

        saved = board[r][c]
        board[r][c] = "#"
        found = (
            (r > 0 and dfs(r - 1, c, idx + 1))
            or (r + 1 < rows and dfs(r + 1, c, idx + 1))
            or (c > 0 and dfs(r, c - 1, idx + 1))
            or (c + 1 < cols and dfs(r, c + 1, idx + 1))
        )
        board[r][c] = saved
        return found

    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):
                return True
    return False


class TestWordSearch(unittest.TestCase):
    def test_standard_cases(self) -> None:
        board = [
            ["A", "B", "C", "E"],
            ["S", "F", "C", "S"],
            ["A", "D", "E", "E"],
        ]
        self.assertTrue(exist([row[:] for row in board], "ABCCED"))
        self.assertTrue(exist([row[:] for row in board], "SEE"))
        self.assertFalse(exist([row[:] for row in board], "ABCB"))

    def test_single_cell_and_empty(self) -> None:
        self.assertTrue(exist([["A"]], "A"))
        self.assertFalse(exist([["A"]], "B"))
        self.assertTrue(exist([], ""))
        self.assertFalse(exist([], "A"))

    def test_board_not_mutated(self) -> None:
        board = [["A", "B"], ["C", "D"]]
        original = [row[:] for row in board]
        self.assertTrue(exist(board, "ABDC"))
        self.assertEqual(board, original)


if __name__ == "__main__":
    unittest.main()
