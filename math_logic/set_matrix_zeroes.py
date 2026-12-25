"""Set Matrix Zeroes.

Problem Statement:
    Given an `m x n` integer matrix `matrix`, if an element is `0`, set its
    entire row and column to `0` in-place.

Complexity:
    Time: O(m * n) where m and n are the matrix dimensions.
    Space: O(1) auxiliary space using the first row and column as markers.
"""

from __future__ import annotations

import unittest


def set_zeroes(matrix: list[list[int]]) -> list[list[int]]:
    """Zero out rows and columns containing `0` in-place and return `matrix`."""
    if not matrix or not matrix[0]:
        return matrix

    rows, cols = len(matrix), len(matrix[0])
    first_row_zero = any(matrix[0][c] == 0 for c in range(cols))
    first_col_zero = any(matrix[r][0] == 0 for r in range(rows))

    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = 0
                matrix[0][c] = 0

    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0

    if first_row_zero:
        for c in range(cols):
            matrix[0][c] = 0

    if first_col_zero:
        for r in range(rows):
            matrix[r][0] = 0

    return matrix


class TestSetMatrixZeroes(unittest.TestCase):
    def test_standard_cases(self) -> None:
        m1 = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
        self.assertEqual(set_zeroes(m1), [[1, 0, 1], [0, 0, 0], [1, 0, 1]])

        m2 = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
        self.assertEqual(set_zeroes(m2), [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]])

    def test_first_row_and_col_edge_cases(self) -> None:
        self.assertEqual(set_zeroes([[1, 0, 3]]), [[0, 0, 0]])
        self.assertEqual(set_zeroes([[1], [0], [3]]), [[0], [0], [0]])
        self.assertEqual(set_zeroes([[1, 2], [3, 4]]), [[1, 2], [3, 4]])
        self.assertEqual(set_zeroes([]), [])


if __name__ == "__main__":
    unittest.main()
