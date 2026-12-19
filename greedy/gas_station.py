"""Gas Station (Single-Pass Greedy).

Problem Statement:
    There are `n` gas stations along a circular route, where station `i`
    provides `gas[i]` fuel and traveling from station `i` to `(i + 1) % n`
    costs `cost[i]` fuel. Starting with an empty tank, return the starting
    station index if you can travel around the circuit once clockwise, or
    `-1` if no valid starting station exists.

Complexity:
    Time: O(n), where n is the number of gas stations.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    """Return a valid starting station index for a full circuit, or -1."""
    if len(gas) != len(cost):
        raise ValueError("gas and cost lists must have the same length.")
    if not gas:
        return -1

    total_tank = 0
    current_tank = 0
    start_index = 0

    for i, (g, c) in enumerate(zip(gas, cost)):
        delta = g - c
        total_tank += delta
        current_tank += delta
        if current_tank < 0:
            # No station in [start_index, i] can reach station i + 1.
            start_index = i + 1
            current_tank = 0

    return start_index if total_tank >= 0 else -1


class TestCanCompleteCircuit(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3)
        self.assertEqual(can_complete_circuit([2, 3, 4], [3, 4, 3]), -1)

    def test_empty_and_single_station(self) -> None:
        self.assertEqual(can_complete_circuit([], []), -1)
        self.assertEqual(can_complete_circuit([5], [5]), 0)
        self.assertEqual(can_complete_circuit([5], [4]), 0)
        self.assertEqual(can_complete_circuit([3], [4]), -1)

    def test_zero_net_deltas_and_duplicates(self) -> None:
        self.assertEqual(can_complete_circuit([2, 2, 2], [2, 2, 2]), 0)
        self.assertEqual(can_complete_circuit([0, 0, 5], [2, 2, 1]), 2)

    def test_start_at_zero_and_end(self) -> None:
        self.assertEqual(can_complete_circuit([5, 1, 2, 3, 4], [4, 4, 1, 5, 1]), 4)
        self.assertEqual(can_complete_circuit([4, 2, 1], [1, 2, 3]), 0)

    def test_mismatched_lengths_raises(self) -> None:
        with self.assertRaises(ValueError):
            can_complete_circuit([1, 2], [1])


if __name__ == "__main__":
    unittest.main()
