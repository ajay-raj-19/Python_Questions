"""Lowest Common Ancestor of a Binary Tree (Post-Order DFS).

Problem Statement:
    Given the root of a binary tree and two target nodes `p` and `q`, return
    their lowest common ancestor (LCA) — the deepest node in the tree that
    has both `p` and `q` as descendants (where a node can be a descendant of
    itself). If either `p` or `q` is not present in the tree, return `None`.

Complexity:
    Time: O(n) where n is the number of nodes in the binary tree.
    Space: O(h) recursion stack where h is the height of the tree
        (O(log n) balanced, O(n) skewed).
"""

from __future__ import annotations

from dataclasses import dataclass
import unittest


@dataclass
class TreeNode:
    val: int
    left: TreeNode | None = None
    right: TreeNode | None = None


def lowest_common_ancestor(
    root: TreeNode | None,
    p: TreeNode | None,
    q: TreeNode | None,
) -> TreeNode | None:
    """Return the lowest common ancestor node of `p` and `q`, or None."""
    if root is None or p is None or q is None:
        return None

    found_p = False
    found_q = False

    def dfs(node: TreeNode | None) -> TreeNode | None:
        nonlocal found_p, found_q
        if node is None:
            return None

        left = dfs(node.left)
        right = dfs(node.right)

        if node is p:
            found_p = True
        if node is q:
            found_q = True
        if node is p or node is q:
            return node

        if left is not None and right is not None:
            return node
        return left if left is not None else right

    candidate = dfs(root)
    return candidate if (found_p and found_q) else None


class TestLowestCommonAncestor(unittest.TestCase):
    def _build_sample_tree(self) -> tuple[TreeNode, dict[int, TreeNode]]:
        #        3
        #       / \
        #      5   1
        #     / \ / \
        #    6  2 0  8
        #      / \
        #     7   4
        nodes = {val: TreeNode(val) for val in [3, 5, 1, 6, 2, 0, 8, 7, 4]}
        nodes[3].left, nodes[3].right = nodes[5], nodes[1]
        nodes[5].left, nodes[5].right = nodes[6], nodes[2]
        nodes[1].left, nodes[1].right = nodes[0], nodes[8]
        nodes[2].left, nodes[2].right = nodes[7], nodes[4]
        return nodes[3], nodes

    def test_lca_is_root(self) -> None:
        root, nodes = self._build_sample_tree()
        self.assertIs(lowest_common_ancestor(root, nodes[5], nodes[1]), nodes[3])
        self.assertIs(lowest_common_ancestor(root, nodes[6], nodes[8]), nodes[3])

    def test_lca_when_one_is_ancestor_of_other(self) -> None:
        root, nodes = self._build_sample_tree()
        self.assertIs(lowest_common_ancestor(root, nodes[5], nodes[4]), nodes[5])
        self.assertIs(lowest_common_ancestor(root, nodes[4], nodes[5]), nodes[5])

    def test_same_node_and_duplicate_values(self) -> None:
        dup_a = TreeNode(7)
        dup_b = TreeNode(7)
        root = TreeNode(7, left=dup_a, right=dup_b)
        self.assertIs(lowest_common_ancestor(root, dup_a, dup_a), dup_a)
        self.assertIs(lowest_common_ancestor(root, dup_a, dup_b), root)

    def test_empty_tree_or_none_target(self) -> None:
        node = TreeNode(1)
        self.assertIsNone(lowest_common_ancestor(None, node, node))
        self.assertIsNone(lowest_common_ancestor(node, None, node))
        self.assertIsNone(lowest_common_ancestor(node, node, None))

    def test_single_node_tree(self) -> None:
        only = TreeNode(10)
        self.assertIs(lowest_common_ancestor(only, only, only), only)

    def test_missing_node_returns_none(self) -> None:
        root, nodes = self._build_sample_tree()
        outsider = TreeNode(99)
        self.assertIsNone(lowest_common_ancestor(root, nodes[5], outsider))
        self.assertIsNone(lowest_common_ancestor(root, outsider, TreeNode(100)))


if __name__ == "__main__":
    unittest.main()
