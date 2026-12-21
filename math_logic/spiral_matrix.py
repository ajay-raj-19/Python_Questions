"""Spiral Matrix.

Problem Statement:
    Given an m x n matrix, return all elements of the matrix in clockwise
    spiral order starting from the top-left corner.

Complexity:
    Time: O(m * n) where m is the number of rows and n is the number of columns.
    Space: O(1) auxiliary space (excluding the output list).
"""

from __future__ import annotations

import unittest


def spiral_order(matrix: list[list[int]]) -> list[int]:
    """Return all elements of `matrix` in clockwise spiral order."""
    if not matrix or not matrix[0]:
        return []

    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    result: list[int] = []

    while top <= bottom and left <= right:
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1

        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1

        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1

    return result


class TestSpiralOrder(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(
            spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
            [1, 2, 3, 6, 9, 8, 7, 4, 5],
        )
        self.assertEqual(
            spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]),
            [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7],
        )

    def test_empty_inputs(self) -> None:
        self.assertEqual(spiral_order([]), [])
        self.assertEqual(spiral_order([[]]), [])

    def test_single_element_row_and_column(self) -> None:
        self.assertEqual(spiral_order([[7]]), [7])
        self.assertEqual(spiral_order([[1, 2, 3, 4]]), [1, 2, 3, 4])
        self.assertEqual(spiral_order([[1], [2], [3], [4]]), [1, 2, 3, 4])

    def test_negative_and_duplicate_values(self) -> None:
        self.assertEqual(
            spiral_order([[-1, -2], [-2, -1]]),
            [-1, -2, -1, -2],
        )

    def test_tall_rectangular_matrix(self) -> None:
        self.assertEqual(
            spiral_order([[1, 2], [3, 4], [5, 6], [7, 8]]),
            [1, 2, 4, 6, 8, 7, 5, 3],
        )


if __name__ == "__main__":
    unittest.main()
