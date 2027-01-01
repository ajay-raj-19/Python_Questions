"""Number of Connected Components in an Undirected Graph (Union-Find).

Problem Statement:
    Given `n` nodes labeled from `0` to `n - 1` and a list of undirected `edges`
    where each edge is `[u, v]`, return the number of connected components in
    the graph.

Complexity:
    Time: O(n + E * alpha(n)) using Disjoint Set Union with path compression
          and union by rank.
    Space: O(n) for the parent and rank arrays.
"""

from __future__ import annotations

import unittest


def count_components(n: int, edges: list[list[int]]) -> int:
    """Return the number of connected components among `n` vertices."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0

    parent = list(range(n))
    rank = [0] * n
    components = n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"edge ({u}, {v}) out of vertex bounds [0, {n - 1}]")
        ru, rv = find(u), find(v)
        if ru == rv:
            continue
        if rank[ru] < rank[rv]:
            parent[ru] = rv
        elif rank[ru] > rank[rv]:
            parent[rv] = ru
        else:
            parent[rv] = ru
            rank[ru] += 1
        components -= 1

    return components


class TestCountComponents(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(count_components(5, [[0, 1], [1, 2], [3, 4]]), 2)
        self.assertEqual(count_components(5, [[0, 1], [1, 2], [2, 3], [3, 4]]), 1)

    def test_redundant_edges_and_isolated_nodes(self) -> None:
        self.assertEqual(count_components(4, [[0, 1], [1, 2], [0, 2]]), 2)
        self.assertEqual(count_components(4, []), 4)
        self.assertEqual(count_components(0, []), 0)

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            count_components(-1, [])
        with self.assertRaises(ValueError):
            count_components(3, [[0, 3]])


if __name__ == "__main__":
    unittest.main()
