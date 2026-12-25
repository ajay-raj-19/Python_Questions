"""Valid Sudoku.

Problem Statement:
    Determine if a `9 x 9` Sudoku board is valid. Only the filled cells
    (digits `'1'`-`'9'`, with `'.'` for empty) need to be validated according to
    row, column, and `3 x 3` sub-box uniqueness rules.

Complexity:
    Time: O(1) — fixed 9 x 9 grid (81 cells).
    Space: O(1) — at most 9 entries per row, column, and sub-box set.
"""

from __future__ import annotations

import unittest


def is_valid_sudoku(board: list[list[str]]) -> bool:
    """Return True if the `9 x 9` Sudoku `board` has no rule conflicts."""
    if len(board) != 9 or any(len(row) != 9 for row in board):
        return False

    rows: list[set[str]] = [set() for _ in range(9)]
    cols: list[set[str]] = [set() for _ in range(9)]
    boxes: list[set[str]] = [set() for _ in range(9)]

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == ".":
                continue
            if val < "1" or val > "9" or len(val) != 1:
                return False
            box_idx = (r // 3) * 3 + (c // 3)
            if val in rows[r] or val in cols[c] or val in boxes[box_idx]:
                return False
            rows[r].add(val)
            cols[c].add(val)
            boxes[box_idx].add(val)

    return True


class TestValidSudoku(unittest.TestCase):
    def test_valid_board(self) -> None:
        board = [
            ["5", "3", ".", ".", "7", ".", ".", ".", "."],
            ["6", ".", ".", "1", "9", "5", ".", ".", "."],
            [".", "9", "8", ".", ".", ".", ".", "6", "."],
            ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
            ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
            ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
            [".", "6", ".", ".", ".", ".", "2", "8", "."],
            [".", ".", ".", "4", "1", "9", ".", ".", "5"],
            [".", ".", ".", ".", "8", ".", ".", "7", "9"],
        ]
        self.assertTrue(is_valid_sudoku(board))

    def test_invalid_box_duplicate(self) -> None:
        board = [
            ["8", "3", ".", ".", "7", ".", ".", ".", "."],
            ["6", ".", ".", "1", "9", "5", ".", ".", "."],
            [".", "9", "8", ".", ".", ".", ".", "6", "."],
            ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
            ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
            ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
            [".", "6", ".", ".", ".", ".", "2", "8", "."],
            [".", ".", ".", "4", "1", "9", ".", ".", "5"],
            [".", ".", ".", ".", "8", ".", ".", "7", "9"],
        ]
        self.assertFalse(is_valid_sudoku(board))

    def test_all_empty_and_bad_shape(self) -> None:
        empty_board = [["." for _ in range(9)] for _ in range(9)]
        self.assertTrue(is_valid_sudoku(empty_board))
        self.assertFalse(is_valid_sudoku([]))


if __name__ == "__main__":
    unittest.main()
