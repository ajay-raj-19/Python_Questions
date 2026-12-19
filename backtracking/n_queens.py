"""N-Queens (Row-by-Row Backtracking).

Problem Statement:
    Place `n` queens on an `n x n` chessboard such that no two queens attack
    each other (no shared row, column, or diagonal). Return all distinct board
    configurations, where `"Q"` denotes a queen and `"."` denotes an empty
    square.

Complexity:
    Time: O(n!), since each row chooses an available column with pruning on
        columns and diagonals.
    Space: O(n) auxiliary space for the recursion stack and conflict sets
        (excluding the output boards).
"""

from __future__ import annotations

import unittest


def solve_n_queens(n: int) -> list[list[str]]:
    """Return all distinct valid `n`-queens board configurations."""
    if n < 0:
        raise ValueError("Board size n must be non-negative.")
    if n == 0:
        return []

    solutions: list[list[str]] = []
    cols: set[int] = set()
    diag1: set[int] = set()  # row - col
    diag2: set[int] = set()  # row + col
    placement: list[int] = [-1] * n

    def backtrack(row: int) -> None:
        if row == n:
            board = [
                "." * col + "Q" + "." * (n - col - 1)
                for col in placement
            ]
            solutions.append(board)
            return

        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            placement[row] = col

            backtrack(row + 1)

            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0)
    return solutions


class TestSolveNQueens(unittest.TestCase):
    def test_n_equals_four(self) -> None:
        expected = [
            [".Q..", "...Q", "Q...", "..Q."],
            ["..Q.", "Q...", "...Q", ".Q.."],
        ]
        self.assertEqual(sorted(solve_n_queens(4)), sorted(expected))

    def test_small_boards(self) -> None:
        self.assertEqual(solve_n_queens(0), [])
        self.assertEqual(solve_n_queens(1), [["Q"]])
        self.assertEqual(solve_n_queens(2), [])
        self.assertEqual(solve_n_queens(3), [])

    def test_solution_counts_for_larger_n(self) -> None:
        self.assertEqual(len(solve_n_queens(5)), 10)
        self.assertEqual(len(solve_n_queens(6)), 4)
        self.assertEqual(len(solve_n_queens(8)), 92)

    def test_all_solutions_are_valid(self) -> None:
        n = 6
        boards = solve_n_queens(n)
        for board in boards:
            self.assertEqual(len(board), n)
            queen_positions: list[tuple[int, int]] = []
            for r, row in enumerate(board):
                self.assertEqual(len(row), n)
                self.assertEqual(row.count("Q"), 1)
                queen_positions.append((r, row.index("Q")))
            for i in range(n):
                r1, c1 = queen_positions[i]
                for j in range(i + 1, n):
                    r2, c2 = queen_positions[j]
                    self.assertNotEqual(c1, c2)
                    self.assertNotEqual(abs(r1 - r2), abs(c1 - c2))

    def test_negative_n_raises(self) -> None:
        with self.assertRaises(ValueError):
            solve_n_queens(-1)


if __name__ == "__main__":
    unittest.main()
