"""Construct Binary Tree from Preorder and Inorder Traversal.

Problem Statement:
    Given two integer arrays `preorder` and `inorder` representing the
    preorder and inorder traversals of a binary tree with unique node values,
    reconstruct and return the binary tree.

Complexity:
    Time: O(n) where n is the number of nodes using an inorder value-to-index map.
    Space: O(n) for the index map and recursion stack.
"""

from __future__ import annotations

from dataclasses import dataclass
import unittest


@dataclass
class TreeNode:
    val: int
    left: TreeNode | None = None
    right: TreeNode | None = None


def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    """Reconstruct a binary tree from its `preorder` and `inorder` traversals."""
    if len(preorder) != len(inorder):
        raise ValueError("preorder and inorder must have the same length")
    if not preorder:
        return None

    inorder_index = {val: idx for idx, val in enumerate(inorder)}
    if len(inorder_index) != len(inorder):
        raise ValueError("tree node values must be unique")

    pre_idx = 0

    def helper(left: int, right: int) -> TreeNode | None:
        nonlocal pre_idx
        if left > right:
            return None

        root_val = preorder[pre_idx]
        pre_idx += 1
        if root_val not in inorder_index:
            raise ValueError(f"value {root_val} missing from inorder traversal")

        mid = inorder_index[root_val]
        if mid < left or mid > right:
            raise ValueError("inconsistent preorder and inorder traversals")

        root = TreeNode(root_val)
        root.left = helper(left, mid - 1)
        root.right = helper(mid + 1, right)
        return root

    return helper(0, len(inorder) - 1)


def to_preorder(root: TreeNode | None) -> list[int]:
    """Return the preorder traversal of `root`."""
    if root is None:
        return []
    return [root.val] + to_preorder(root.left) + to_preorder(root.right)


def to_inorder(root: TreeNode | None) -> list[int]:
    """Return the inorder traversal of `root`."""
    if root is None:
        return []
    return to_inorder(root.left) + [root.val] + to_inorder(root.right)


class TestBuildTree(unittest.TestCase):
    def test_standard_tree(self) -> None:
        preorder = [3, 9, 20, 15, 7]
        inorder = [9, 3, 15, 20, 7]
        tree = build_tree(preorder, inorder)
        self.assertEqual(to_preorder(tree), preorder)
        self.assertEqual(to_inorder(tree), inorder)

    def test_skewed_single_and_empty(self) -> None:
        self.assertIsNone(build_tree([], []))

        single = build_tree([-1], [-1])
        self.assertEqual(to_preorder(single), [-1])
        self.assertEqual(to_inorder(single), [-1])

        left_skew = build_tree([3, 2, 1], [1, 2, 3])
        self.assertEqual(to_preorder(left_skew), [3, 2, 1])
        self.assertEqual(to_inorder(left_skew), [1, 2, 3])

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            build_tree([1, 2], [1])
        with self.assertRaises(ValueError):
            build_tree([1, 2], [1, 3])


if __name__ == "__main__":
    unittest.main()
