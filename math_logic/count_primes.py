"""Count Primes (Sieve of Eratosthenes).

Problem Statement:
    Given an integer `n`, return the number of prime numbers strictly less
    than `n`.

Complexity:
    Time: O(n log log n) using the Sieve of Eratosthenes.
    Space: O(n) for the primality boolean array.
"""

from __future__ import annotations

import math
import unittest


def count_primes(n: int) -> int:
    """Return the count of prime numbers strictly less than `n`."""
    if n <= 2:
        return 0

    is_prime = bytearray([1]) * n
    is_prime[0] = 0
    is_prime[1] = 0

    limit = math.isqrt(n - 1)
    for p in range(2, limit + 1):
        if is_prime[p]:
            start = p * p
            count = ((n - 1 - start) // p) + 1
            is_prime[start:n:p] = bytearray(count)

    return sum(is_prime)


class TestCountPrimes(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(count_primes(10), 4)
        self.assertEqual(count_primes(20), 8)
        self.assertEqual(count_primes(100), 25)

    def test_small_and_boundary_inputs(self) -> None:
        self.assertEqual(count_primes(-5), 0)
        self.assertEqual(count_primes(0), 0)
        self.assertEqual(count_primes(1), 0)
        self.assertEqual(count_primes(2), 0)
        self.assertEqual(count_primes(3), 1)
        self.assertEqual(count_primes(4), 2)


if __name__ == "__main__":
    unittest.main()
