"""Rotate Image (In-Place 90-Degree Clockwise Matrix Rotation).

Problem Statement:
    Given an n x n 2D matrix representing an image, rotate the image by
    90 degrees clockwise in place without allocating another 2D matrix.
    A clockwise 90-degree rotation is equivalent to transposing the matrix
    across its main diagonal and then reversing each row.

Complexity:
    Time: O(n^2), where n is the dimension of the square matrix.
    Space: O(1) auxiliary space (in-place modification).
"""

from __future__ import annotations

import unittest


def rotate_image(matrix: list[list[int]]) -> None:
    """Rotate an n x n matrix 90 degrees clockwise in place."""
    n = len(matrix)
    if n == 0:
        return

    for row in matrix:
        if len(row) != n:
            raise ValueError("Input matrix must be square (n x n).")

    # Step 1: Transpose across the main diagonal.
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Reverse each row.
    for row in matrix:
        row.reverse()


class TestRotateImage(unittest.TestCase):
    def test_3x3_matrix(self) -> None:
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9],
        ]
        rotate_image(matrix)
        self.assertEqual(
            matrix,
            [
                [7, 4, 1],
                [8, 5, 2],
                [9, 6, 3],
            ],
        )

    def test_4x4_matrix(self) -> None:
        matrix = [
            [5, 1, 9, 11],
            [2, 4, 8, 10],
            [13, 3, 6, 7],
            [15, 14, 12, 16],
        ]
        rotate_image(matrix)
        self.assertEqual(
            matrix,
            [
                [15, 13, 2, 5],
                [14, 3, 4, 1],
                [12, 6, 8, 9],
                [16, 7, 10, 11],
            ],
        )

    def test_empty_and_single_element(self) -> None:
        empty: list[list[int]] = []
        rotate_image(empty)
        self.assertEqual(empty, [])

        single = [[42]]
        rotate_image(single)
        self.assertEqual(single, [[42]])

    def test_2x2_negative_and_duplicates(self) -> None:
        matrix = [[-1, 2], [2, -5]]
        rotate_image(matrix)
        self.assertEqual(matrix, [[2, -1], [-5, 2]])

    def test_four_rotations_restore_original(self) -> None:
        original = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        matrix = [row[:] for row in original]
        for _ in range(4):
            rotate_image(matrix)
        self.assertEqual(matrix, original)

    def test_non_square_raises(self) -> None:
        with self.assertRaises(ValueError):
            rotate_image([[1, 2, 3], [4, 5, 6]])


if __name__ == "__main__":
    unittest.main()
