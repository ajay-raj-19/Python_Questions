"""Number of 1 Bits (Hamming Weight).

Problem Statement:
    Given a non-negative integer `n`, return the number of `1` bits in its
    binary representation (also known as the Hamming weight).

Complexity:
    Time: O(k) where k is the number of set bits (Brian Kernighan's algorithm).
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def hamming_weight(n: int) -> int:
    """Return the count of set bits in the non-negative integer `n`."""
    if n < 0:
        raise ValueError("n must be non-negative")

    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


class TestHammingWeight(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(hamming_weight(11), 3)
        self.assertEqual(hamming_weight(128), 1)
        self.assertEqual(hamming_weight(0b11111111111111111111111111111101), 31)

    def test_zero_and_powers_of_two(self) -> None:
        self.assertEqual(hamming_weight(0), 0)
        self.assertEqual(hamming_weight(1), 1)
        self.assertEqual(hamming_weight(1024), 1)

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            hamming_weight(-1)


if __name__ == "__main__":
    unittest.main()
