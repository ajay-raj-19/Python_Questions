"""Invert Binary Tree.

Problem Statement:
    Given the `root` of a binary tree, invert the tree (mirror it by swapping
    every node's left and right children) and return its root.

Complexity:
    Time: O(n) where n is the number of nodes in the binary tree.
    Space: O(h) where h is the height of the tree for the BFS/DFS stack.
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


def invert_tree(root: TreeNode | None) -> TreeNode | None:
    """Mirror the binary tree in-place and return `root`."""
    if root is None:
        return None

    queue: deque[TreeNode] = deque([root])
    while queue:
        node = queue.popleft()
        node.left, node.right = node.right, node.left
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)

    return root


def to_level_list(root: TreeNode | None) -> list[int | None]:
    """Serialize a binary tree in level order (trimming trailing Nones)."""
    if root is None:
        return []
    result: list[int | None] = []
    queue: deque[TreeNode | None] = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            result.append(None)
        else:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
    while result and result[-1] is None:
        result.pop()
    return result


class TestInvertBinaryTree(unittest.TestCase):
    def test_standard_tree(self) -> None:
        root = TreeNode(
            4,
            TreeNode(2, TreeNode(1), TreeNode(3)),
            TreeNode(7, TreeNode(6), TreeNode(9)),
        )
        inverted = invert_tree(root)
        self.assertEqual(to_level_list(inverted), [4, 7, 2, 9, 6, 3, 1])

    def test_asymmetric_and_empty(self) -> None:
        root = TreeNode(2, TreeNode(1), None)
        self.assertEqual(to_level_list(invert_tree(root)), [2, None, 1])
        self.assertIsNone(invert_tree(None))
        self.assertEqual(to_level_list(invert_tree(TreeNode(5))), [5])


if __name__ == "__main__":
    unittest.main()
