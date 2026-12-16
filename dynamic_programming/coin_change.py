"""Coin Change.

Problem Statement:
    Given an integer array `coins` representing coin denominations and an
    integer `amount` representing a total amount of money, return the fewest
    number of coins needed to make up that amount, or -1 if impossible.

Complexity:
    Time: O(amount * len(coins)).
    Space: O(amount) for the bottom-up DP table.
"""

from __future__ import annotations

import unittest


def coin_change(coins: list[int], amount: int) -> int:
    """Return the minimum number of coins required to form `amount`, or -1."""
    if amount < 0:
        return -1
    if amount == 0:
        return 0

    valid_coins = [coin for coin in coins if coin > 0]
    if not valid_coins:
        return -1

    inf = amount + 1
    dp = [inf] * (amount + 1)
    dp[0] = 0

    for current in range(1, amount + 1):
        for coin in valid_coins:
            if coin <= current:
                dp[current] = min(dp[current], dp[current - coin] + 1)

    return dp[amount] if dp[amount] <= amount else -1


class TestCoinChange(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(coin_change([1, 2, 5], 11), 3)
        self.assertEqual(coin_change([1, 3, 4], 6), 2)

    def test_impossible_amount(self) -> None:
        self.assertEqual(coin_change([2], 3), -1)
        self.assertEqual(coin_change([], 5), -1)

    def test_zero_and_negative_amount(self) -> None:
        self.assertEqual(coin_change([1, 2, 5], 0), 0)
        self.assertEqual(coin_change([], 0), 0)
        self.assertEqual(coin_change([1, 2], -3), -1)

    def test_single_coin_and_duplicates(self) -> None:
        self.assertEqual(coin_change([5], 5), 1)
        self.assertEqual(coin_change([2, 2, 5], 9), 3)


if __name__ == "__main__":
    unittest.main()
