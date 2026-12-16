"""Validate Binary Search Tree.

Problem Statement:
    Given the `root` of a binary tree, determine if it is a valid binary search
    tree (BST), where every node in the left subtree is strictly less than the
    node's value and every node in the right subtree is strictly greater.

Complexity:
    Time: O(n) where n is the number of nodes in the tree.
    Space: O(h) where h is the height of the tree for the recursion stack.
"""

from __future__ import annotations

from dataclasses import dataclass
import unittest


@dataclass
class TreeNode:
    val: int
    left: TreeNode | None = None
    right: TreeNode | None = None


def is_valid_bst(root: TreeNode | None) -> bool:
    """Return True if the binary tree rooted at `root` is a valid strict BST."""

    def validate(
        node: TreeNode | None,
        lower: int | None,
        upper: int | None,
    ) -> bool:
        if node is None:
            return True
        if lower is not None and node.val <= lower:
            return False
        if upper is not None and node.val >= upper:
            return False
        return validate(node.left, lower, node.val) and validate(
            node.right, node.val, upper
        )

    return validate(root, None, None)


class TestIsValidBST(unittest.TestCase):
    def test_valid_bst(self) -> None:
        root = TreeNode(2, TreeNode(1), TreeNode(3))
        self.assertTrue(is_valid_bst(root))

    def test_invalid_immediate_child(self) -> None:
        root = TreeNode(
            5,
            TreeNode(1),
            TreeNode(4, TreeNode(3), TreeNode(6)),
        )
        self.assertFalse(is_valid_bst(root))

    def test_invalid_deep_descendant_violates_ancestor_bound(self) -> None:
        root = TreeNode(
            5,
            TreeNode(4),
            TreeNode(6, TreeNode(3), TreeNode(7)),
        )
        self.assertFalse(is_valid_bst(root))

    def test_duplicate_values_are_invalid(self) -> None:
        self.assertFalse(is_valid_bst(TreeNode(2, TreeNode(2), None)))
        self.assertFalse(is_valid_bst(TreeNode(2, None, TreeNode(2))))

    def test_negative_values_valid(self) -> None:
        root = TreeNode(0, TreeNode(-5, TreeNode(-10), TreeNode(-2)), TreeNode(5))
        self.assertTrue(is_valid_bst(root))

    def test_empty_and_single_node(self) -> None:
        self.assertTrue(is_valid_bst(None))
        self.assertTrue(is_valid_bst(TreeNode(-100)))


if __name__ == "__main__":
    unittest.main()
