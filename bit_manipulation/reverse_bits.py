"""Reverse Bits.

Problem Statement:
    Reverse the bits of a given 32-bit unsigned integer `n`. Any bits beyond
    32 bits are ignored by masking `n` to 32 bits. Raises ValueError if `n`
    is negative.

Complexity:
    Time: O(1) — fixed 32-bit loop (32 iterations).
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def reverse_bits(n: int) -> int:
    """Return the integer obtained by reversing the lower 32 bits of `n`."""
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")

    value = n & 0xFFFFFFFF
    result = 0
    for _ in range(32):
        result = (result << 1) | (value & 1)
        value >>= 1
    return result


class TestReverseBits(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(reverse_bits(0b00000010100101000001111010011100), 964176192)
        self.assertEqual(
            reverse_bits(0b11111111111111111111111111111101),
            3221225471,
        )

    def test_zero_and_all_ones(self) -> None:
        self.assertEqual(reverse_bits(0), 0)
        self.assertEqual(reverse_bits(0xFFFFFFFF), 0xFFFFFFFF)

    def test_single_bit_positions(self) -> None:
        self.assertEqual(reverse_bits(1), 1 << 31)
        self.assertEqual(reverse_bits(1 << 31), 1)
        self.assertEqual(reverse_bits(1 << 15), 1 << 16)

    def test_involution(self) -> None:
        for sample in (0, 1, 42, 0x12345678, 0xDEADBEEF, 0xFFFFFFFF):
            self.assertEqual(reverse_bits(reverse_bits(sample)), sample)

    def test_negative_raises_and_masks_upper_bits(self) -> None:
        with self.assertRaises(ValueError):
            reverse_bits(-1)
        self.assertEqual(reverse_bits((1 << 32) | 1), 1 << 31)


if __name__ == "__main__":
    unittest.main()
