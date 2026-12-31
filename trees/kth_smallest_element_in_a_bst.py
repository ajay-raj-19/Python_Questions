"""Kth Smallest Element in a BST.

Problem Statement:
    Given the `root` of a binary search tree and an integer `k` (1-indexed),
    return the `k`-th smallest value among all node values in the tree.

Complexity:
    Time: O(H + k) where H is the tree height using iterative inorder traversal.
    Space: O(H) for the explicit traversal stack.
"""

from __future__ import annotations

from dataclasses import dataclass
import unittest


@dataclass
class TreeNode:
    val: int
    left: TreeNode | None = None
    right: TreeNode | None = None


def kth_smallest(root: TreeNode | None, k: int) -> int:
    """Return the 1-indexed `k`-th smallest value in the BST."""
    if k <= 0:
        raise ValueError("k must be positive")

    stack: list[TreeNode] = []
    curr = root
    remaining = k

    while curr is not None or stack:
        while curr is not None:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        remaining -= 1
        if remaining == 0:
            return curr.val
        curr = curr.right

    raise ValueError("k exceeds the number of nodes in the BST")


class TestKthSmallest(unittest.TestCase):
    def test_standard_cases(self) -> None:
        bst1 = TreeNode(3, TreeNode(1, None, TreeNode(2)), TreeNode(4))
        self.assertEqual(kth_smallest(bst1, 1), 1)
        self.assertEqual(kth_smallest(bst1, 3), 3)

        bst2 = TreeNode(
            5,
            TreeNode(3, TreeNode(2, TreeNode(1)), TreeNode(4)),
            TreeNode(6),
        )
        self.assertEqual(kth_smallest(bst2, 3), 3)
        self.assertEqual(kth_smallest(bst2, 6), 6)

    def test_invalid_k_or_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            kth_smallest(None, 1)
        with self.assertRaises(ValueError):
            kth_smallest(TreeNode(1), 0)
        with self.assertRaises(ValueError):
            kth_smallest(TreeNode(1), 2)


if __name__ == "__main__":
    unittest.main()
