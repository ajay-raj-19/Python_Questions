"""Search a 2D Matrix.

Problem Statement:
    Given an `m x n` integer matrix where each row is sorted in non-decreasing
    order and the first integer of each row is greater than the last integer of
    the previous row, return True if `target` is in `matrix` and False otherwise.

Complexity:
    Time: O(log(m * n)) via binary search over the flattened matrix index space.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def search_matrix(matrix: list[list[int]], target: int) -> bool:
    """Return True if `target` exists in the sorted 2D `matrix`."""
    if not matrix or not matrix[0]:
        return False

    rows, cols = len(matrix), len(matrix[0])
    left, right = 0, rows * cols - 1

    while left <= right:
        mid = left + (right - left) // 2
        value = matrix[mid // cols][mid % cols]
        if value == target:
            return True
        if value < target:
            left = mid + 1
        else:
            right = mid - 1

    return False


class TestSearchMatrix(unittest.TestCase):
    def test_standard_cases(self) -> None:
        matrix = [
            [1, 3, 5, 7],
            [10, 11, 16, 20],
            [23, 30, 34, 60],
        ]
        self.assertTrue(search_matrix(matrix, 3))
        self.assertTrue(search_matrix(matrix, 60))
        self.assertTrue(search_matrix(matrix, 1))
        self.assertFalse(search_matrix(matrix, 13))

    def test_empty_and_single_element(self) -> None:
        self.assertFalse(search_matrix([], 1))
        self.assertFalse(search_matrix([[]], 1))
        self.assertTrue(search_matrix([[5]], 5))
        self.assertFalse(search_matrix([[5]], 2))


if __name__ == "__main__":
    unittest.main()
