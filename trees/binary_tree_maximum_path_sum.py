"""Binary Tree Maximum Path Sum.

Problem Statement:
    Given the `root` of a non-empty binary tree, return the maximum path sum of
    any non-empty path. A path is a sequence of nodes where each adjacent pair
    has an edge and no node appears more than once; it need not pass through
    the root.

Complexity:
    Time: O(n) where n is the number of nodes in the binary tree.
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


def max_path_sum(root: TreeNode | None) -> int:
    """Return the maximum path sum in the binary tree rooted at `root`."""
    if root is None:
        raise ValueError("root must not be None")

    best = root.val

    def max_gain(node: TreeNode | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left_gain = max(0, max_gain(node.left))
        right_gain = max(0, max_gain(node.right))
        best = max(best, node.val + left_gain + right_gain)
        return node.val + max(left_gain, right_gain)

    max_gain(root)
    return best


class TestMaxPathSum(unittest.TestCase):
    def test_standard_cases(self) -> None:
        root1 = TreeNode(1, TreeNode(2), TreeNode(3))
        self.assertEqual(max_path_sum(root1), 6)

        root2 = TreeNode(
            -10,
            TreeNode(9),
            TreeNode(20, TreeNode(15), TreeNode(7)),
        )
        self.assertEqual(max_path_sum(root2), 42)

    def test_all_negative_values(self) -> None:
        root = TreeNode(-3, TreeNode(-5), TreeNode(-2))
        self.assertEqual(max_path_sum(root), -2)
        self.assertEqual(max_path_sum(TreeNode(-7)), -7)

    def test_empty_tree_raises(self) -> None:
        with self.assertRaises(ValueError):
            max_path_sum(None)


if __name__ == "__main__":
    unittest.main()
