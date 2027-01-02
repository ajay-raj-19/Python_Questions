"""Redundant Connection (Union-Find Cycle Edge).

Problem Statement:
    In an undirected graph starting as a tree with `n` nodes labeled `1` to
    `n`, one additional edge was added, creating a cycle. Given `edges`, return
    an edge that can be removed so the resulting graph is a tree of `n` nodes.
    If multiple answers exist, return the edge that occurs last in `edges`.

Complexity:
    Time: O(n * alpha(n)) using Disjoint Set Union with path compression.
    Space: O(n) for the parent and rank arrays.
"""

from __future__ import annotations

import unittest


def find_redundant_connection(edges: list[list[int]]) -> list[int]:
    """Return the last edge in `edges` that creates a cycle."""
    if not edges:
        raise ValueError("edges must not be empty")

    n = len(edges)
    parent = list(range(n + 1))
    rank = [0] * (n + 1)

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        if not (1 <= u <= n and 1 <= v <= n):
            raise ValueError(f"edge ({u}, {v}) out of vertex bounds [1, {n}]")
        ru, rv = find(u), find(v)
        if ru == rv:
            return [u, v]
        if rank[ru] < rank[rv]:
            parent[ru] = rv
        elif rank[ru] > rank[rv]:
            parent[rv] = ru
        else:
            parent[rv] = ru
            rank[ru] += 1

    raise ValueError("no redundant cycle edge found")


class TestRedundantConnection(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(find_redundant_connection([[1, 2], [1, 3], [2, 3]]), [2, 3])
        self.assertEqual(
            find_redundant_connection([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]),
            [1, 4],
        )

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            find_redundant_connection([])
        with self.assertRaises(ValueError):
            find_redundant_connection([[1, 2], [2, 3]])


if __name__ == "__main__":
    unittest.main()
