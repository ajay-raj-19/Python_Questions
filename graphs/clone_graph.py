"""Clone Graph.

Problem Statement:
    Given a reference to a node in a connected undirected graph, return a deep
    copy (clone) of the graph. Each node contains an integer `val` and a list
    of its `neighbors`.

Complexity:
    Time: O(V + E) where V is the number of vertices and E is the number of edges.
    Space: O(V) for the clone mapping and DFS recursion stack.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import unittest


@dataclass(eq=False)
class GraphNode:
    val: int
    neighbors: list[GraphNode] = field(default_factory=list)


def clone_graph(node: GraphNode | None) -> GraphNode | None:
    """Return a deep copy of the undirected graph reachable from `node`."""
    if node is None:
        return None

    clones: dict[GraphNode, GraphNode] = {}

    def dfs(curr: GraphNode) -> GraphNode:
        if curr in clones:
            return clones[curr]
        copy = GraphNode(curr.val)
        clones[curr] = copy
        for neighbor in curr.neighbors:
            copy.neighbors.append(dfs(neighbor))
        return copy

    return dfs(node)


class TestCloneGraph(unittest.TestCase):
    def test_four_node_cycle(self) -> None:
        n1 = GraphNode(1)
        n2 = GraphNode(2)
        n3 = GraphNode(3)
        n4 = GraphNode(4)
        n1.neighbors = [n2, n4]
        n2.neighbors = [n1, n3]
        n3.neighbors = [n2, n4]
        n4.neighbors = [n1, n3]

        cloned = clone_graph(n1)
        self.assertIsNotNone(cloned)
        assert cloned is not None
        self.assertIsNot(cloned, n1)
        self.assertEqual(cloned.val, 1)
        self.assertEqual([nb.val for nb in cloned.neighbors], [2, 4])

        c2, c4 = cloned.neighbors
        self.assertIsNot(c2, n2)
        self.assertIsNot(c4, n4)
        self.assertIs(c2.neighbors[0], cloned)
        self.assertIs(c2.neighbors[1], c4.neighbors[1])
        self.assertEqual(c2.neighbors[1].val, 3)

    def test_single_node_and_none(self) -> None:
        self.assertIsNone(clone_graph(None))

        isolated = GraphNode(7)
        cloned = clone_graph(isolated)
        self.assertIsNotNone(cloned)
        assert cloned is not None
        self.assertIsNot(cloned, isolated)
        self.assertEqual(cloned.val, 7)
        self.assertEqual(cloned.neighbors, [])


if __name__ == "__main__":
    unittest.main()
