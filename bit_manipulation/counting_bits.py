"""Counting Bits (Bitwise DP).

Problem Statement:
    Given a non-negative integer `n`, return a list `ans` of length `n + 1`
    such that for each `i` in `[0, n]`, `ans[i]` is the number of `1` bits
    in the binary representation of `i`.

Complexity:
    Time: O(n), using the recurrence `ans[i] = ans[i >> 1] + (i & 1)`.
    Space: O(n) for the output list (O(1) extra auxiliary space).
"""

from __future__ import annotations

import unittest


def count_bits(n: int) -> list[int]:
    """Return the popcount for every integer from 0 through `n` inclusive."""
    if n < 0:
        raise ValueError("n must be a non-negative integer.")

    counts = [0] * (n + 1)
    for i in range(1, n + 1):
        counts[i] = counts[i >> 1] + (i & 1)
    return counts


class TestCountBits(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(count_bits(2), [0, 1, 1])
        self.assertEqual(count_bits(5), [0, 1, 1, 2, 1, 2])

    def test_zero_and_one(self) -> None:
        self.assertEqual(count_bits(0), [0])
        self.assertEqual(count_bits(1), [0, 1])

    def test_powers_of_two_and_mersenne_numbers(self) -> None:
        result = count_bits(16)
        self.assertEqual(result[4], 1)
        self.assertEqual(result[7], 3)
        self.assertEqual(result[8], 1)
        self.assertEqual(result[15], 4)
        self.assertEqual(result[16], 1)

    def test_matches_builtin_bit_count(self) -> None:
        expected = [i.bit_count() for i in range(101)]
        self.assertEqual(count_bits(100), expected)

    def test_negative_input_raises(self) -> None:
        with self.assertRaises(ValueError):
            count_bits(-1)


if __name__ == "__main__":
    unittest.main()
