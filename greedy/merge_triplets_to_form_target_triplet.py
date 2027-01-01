"""Merge Triplets to Form Target Triplet.

Problem Statement:
    Given a list of integer triplets `triplets` and a `target = [x, y, z]`,
    you may repeatedly pick two triplets `a` and `b` and update `b` to
    `[max(a[0], b[0]), max(a[1], b[1]), max(a[2], b[2])]`. Return True if it is
    possible to obtain `target`.

Complexity:
    Time: O(n) where n is len(triplets).
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def merge_triplets(triplets: list[list[int]], target: list[int]) -> bool:
    """Return True if `target` can be formed by element-wise max merging."""
    if len(target) != 3:
        raise ValueError("target must be a 3-element triplet")

    tx, ty, tz = target
    found_x = found_y = found_z = False

    for x, y, z in triplets:
        if x > tx or y > ty or z > tz:
            continue
        if x == tx:
            found_x = True
        if y == ty:
            found_y = True
        if z == tz:
            found_z = True
        if found_x and found_y and found_z:
            return True

    return False


class TestMergeTriplets(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertTrue(merge_triplets([[2, 5, 3], [1, 8, 4], [1, 7, 5]], [2, 7, 5]))
        self.assertFalse(merge_triplets([[3, 4, 5], [4, 5, 6]], [3, 2, 5]))
        self.assertTrue(merge_triplets([[2, 5, 3], [2, 3, 4], [1, 2, 5], [5, 2, 3]], [5, 5, 5]))

    def test_empty_and_exact_match(self) -> None:
        self.assertFalse(merge_triplets([], [1, 2, 3]))
        self.assertTrue(merge_triplets([[1, 2, 3]], [1, 2, 3]))
        with self.assertRaises(ValueError):
            merge_triplets([[1, 2, 3]], [1, 2])


if __name__ == "__main__":
    unittest.main()
