"""Power of Two.

Problem Statement:
    Given an integer `n`, return True if it is a power of two (`n == 2^x` for
    some non-negative integer `x`), or False otherwise.

Complexity:
    Time: O(1) using a single bitwise check `n > 0 and (n & (n - 1)) == 0`.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def is_power_of_two(n: int) -> bool:
    """Return True if `n` is an exact power of two."""
    return n > 0 and (n & (n - 1)) == 0


class TestPowerOfTwo(unittest.TestCase):
    def test_powers_of_two(self) -> None:
        for exp in range(0, 32):
            self.assertTrue(is_power_of_two(1 << exp))

    def test_non_powers_and_non_positive(self) -> None:
        for val in (-16, -2, -1, 0, 3, 5, 6, 12, 1023, 1025):
            self.assertFalse(is_power_of_two(val))


if __name__ == "__main__":
    unittest.main()
