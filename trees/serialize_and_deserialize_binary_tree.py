"""Serialize and Deserialize Binary Tree (Preorder DFS with Null Markers).

Problem Statement:
    Design a codec to serialize a binary tree into a string representation and
    deserialize that string back into an identical binary tree structure.
    Preorder traversal with explicit null markers (`#`) uniquely encodes any
    binary tree so it can be reconstructed unambiguously in linear time.

Complexity:
    Time: O(n) for both serialization and deserialization, where n is the
          number of nodes in the tree.
    Space: O(n) for the serialized string, token list, and recursion stack
           (worst case for a skewed tree).
"""

from __future__ import annotations

import unittest
from dataclasses import dataclass


@dataclass
class TreeNode:
    val: int
    left: TreeNode | None = None
    right: TreeNode | None = None


class Codec:
    """Serialize and deserialize binary trees using preorder traversal."""

    NULL_MARKER = "#"
    DELIMITER = ","

    def serialize(self, root: TreeNode | None) -> str:
        """Encode a binary tree to a single comma-separated string."""
        tokens: list[str] = []

        def dfs(node: TreeNode | None) -> None:
            if node is None:
                tokens.append(self.NULL_MARKER)
                return
            tokens.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return self.DELIMITER.join(tokens)

    def deserialize(self, data: str) -> TreeNode | None:
        """Decode a string produced by `serialize` back into a binary tree."""
        if not data:
            return None

        tokens = iter(data.split(self.DELIMITER))

        def build() -> TreeNode | None:
            token = next(tokens, None)
            if token is None:
                raise ValueError("Truncated serialized binary tree data.")
            if token == self.NULL_MARKER:
                return None
            node = TreeNode(int(token))
            node.left = build()
            node.right = build()
            return node

        root = build()
        if next(tokens, None) is not None:
            raise ValueError("Unexpected trailing tokens in serialized tree data.")
        return root


def trees_equal(a: TreeNode | None, b: TreeNode | None) -> bool:
    """Return True if two binary trees have identical structure and values."""
    if a is None and b is None:
        return True
    if a is None or b is None:
        return False
    return (
        a.val == b.val
        and trees_equal(a.left, b.left)
        and trees_equal(a.right, b.right)
    )


class TestSerializeDeserializeBinaryTree(unittest.TestCase):
    def setUp(self) -> None:
        self.codec = Codec()

    def test_balanced_and_asymmetric_tree(self) -> None:
        root = TreeNode(
            1,
            TreeNode(2),
            TreeNode(3, TreeNode(4), TreeNode(5)),
        )
        encoded = self.codec.serialize(root)
        decoded = self.codec.deserialize(encoded)
        self.assertTrue(trees_equal(root, decoded))

    def test_empty_and_single_node(self) -> None:
        encoded_empty = self.codec.serialize(None)
        self.assertIsNone(self.codec.deserialize(encoded_empty))
        self.assertIsNone(self.codec.deserialize(""))

        single = TreeNode(0)
        self.assertTrue(trees_equal(single, self.codec.deserialize(self.codec.serialize(single))))

    def test_skewed_trees(self) -> None:
        left_skewed = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4))))
        self.assertTrue(
            trees_equal(left_skewed, self.codec.deserialize(self.codec.serialize(left_skewed)))
        )

        right_skewed = TreeNode(1, right=TreeNode(2, right=TreeNode(3)))
        self.assertTrue(
            trees_equal(right_skewed, self.codec.deserialize(self.codec.serialize(right_skewed)))
        )

    def test_negative_and_duplicate_values(self) -> None:
        root = TreeNode(
            -10,
            TreeNode(-10, TreeNode(5)),
            TreeNode(5, right=TreeNode(-100)),
        )
        decoded = self.codec.deserialize(self.codec.serialize(root))
        self.assertTrue(trees_equal(root, decoded))

    def test_malformed_input_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.codec.deserialize("1,2,#")
        with self.assertRaises(ValueError):
            self.codec.deserialize("1,#,#,2")


if __name__ == "__main__":
    unittest.main()
