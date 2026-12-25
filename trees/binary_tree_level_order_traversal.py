"""Binary Tree Level Order Traversal.

Problem Statement:
    Given the `root` of a binary tree, return the level-order traversal of its
    nodes' values (from left to right, level by level).

Complexity:
    Time: O(n) where n is the number of nodes in the binary tree.
    Space: O(w) where w is the maximum width of the tree for the BFS queue.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
import unittest


@dataclass
class TreeNode:
    val: int
    left: TreeNode | None = None
    right: TreeNode | None = None


def level_order(root: TreeNode | None) -> list[list[int]]:
    """Return the level-order traversal of the binary tree rooted at `root`."""
    if root is None:
        return []

    result: list[list[int]] = []
    queue: deque[TreeNode] = deque([root])

    while queue:
        level: list[int] = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        result.append(level)

    return result


class TestLevelOrder(unittest.TestCase):
    def test_standard_tree(self) -> None:
        root = TreeNode(
            3,
            TreeNode(9),
            TreeNode(20, TreeNode(15), TreeNode(7)),
        )
        self.assertEqual(level_order(root), [[3], [9, 20], [15, 7]])

    def test_skewed_tree(self) -> None:
        root = TreeNode(1, TreeNode(2, TreeNode(3)))
        self.assertEqual(level_order(root), [[1], [2], [3]])

    def test_empty_and_single_node(self) -> None:
        self.assertEqual(level_order(None), [])
        self.assertEqual(level_order(TreeNode(1)), [[1]])


if __name__ == "__main__":
    unittest.main()
