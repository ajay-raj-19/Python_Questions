"""Network Delay Time (Dijkstra's Shortest Path).

Problem Statement:
    Given `n` network nodes labeled `1` to `n`, directed weighted edges
    `times` where `(u, v, w)` takes `w` units of time from `u` to `v`, and a
    starting node `k`, return the minimum time for all `n` nodes to receive the
    signal, or `-1` if at least one node is unreachable.

Complexity:
    Time: O(E log V) using Dijkstra's algorithm with a binary min-heap.
    Space: O(V + E) for the adjacency list, distance map, and priority queue.
"""

from __future__ import annotations

import heapq
import unittest
from collections import defaultdict


def network_delay_time(times: list[list[int]], n: int, k: int) -> int:
    """Return the time for all `n` nodes to receive a signal from node `k`, or -1."""
    if n <= 0 or k < 1 or k > n:
        return -1

    graph: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for src, dst, weight in times:
        graph[src].append((dst, weight))

    distances: dict[int, int] = {}
    heap: list[tuple[int, int]] = [(0, k)]

    while heap and len(distances) < n:
        dist, node = heapq.heappop(heap)
        if node in distances:
            continue
        distances[node] = dist
        for neighbor, weight in graph.get(node, ()):
            if neighbor not in distances:
                heapq.heappush(heap, (dist + weight, neighbor))

    if len(distances) != n:
        return -1
    return max(distances.values())


class TestNetworkDelayTime(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2)
        self.assertEqual(network_delay_time([[1, 2, 1]], 2, 1), 1)

    def test_unreachable_node(self) -> None:
        self.assertEqual(network_delay_time([[1, 2, 1]], 2, 2), -1)
        self.assertEqual(network_delay_time([], 3, 1), -1)

    def test_single_node_and_parallel_edges(self) -> None:
        self.assertEqual(network_delay_time([], 1, 1), 0)
        self.assertEqual(
            network_delay_time([[1, 2, 5], [1, 2, 2], [2, 3, 3], [1, 3, 10]], 3, 1),
            5,
        )

    def test_zero_weight_edges(self) -> None:
        self.assertEqual(network_delay_time([[1, 2, 0], [2, 3, 0]], 3, 1), 0)


if __name__ == "__main__":
    unittest.main()
