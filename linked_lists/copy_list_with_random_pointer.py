"""Copy List with Random Pointer.

Problem Statement:
    Given the `head` of a linked list where each node contains an additional
    `random` pointer (pointing to any node in the list or `None`), construct
    and return a deep copy of the list.

Complexity:
    Time: O(n) where n is the number of nodes in the linked list (3 linear passes).
    Space: O(1) auxiliary space by interleaving cloned nodes (excluding output).
"""

from __future__ import annotations

from dataclasses import dataclass
import unittest


@dataclass
class Node:
    val: int
    next: Node | None = None
    random: Node | None = None


def copy_random_list(head: Node | None) -> Node | None:
    """Return a deep copy of a linked list with `next` and `random` pointers."""
    if head is None:
        return None

    # 1. Interleave each cloned node right after its original node.
    curr: Node | None = head
    while curr is not None:
        clone = Node(curr.val, next=curr.next)
        curr.next = clone
        curr = clone.next

    # 2. Wire `random` pointers on the interleaved clones.
    curr = head
    while curr is not None:
        clone = curr.next
        if clone is not None and curr.random is not None:
            clone.random = curr.random.next
        curr = clone.next if clone is not None else None

    # 3. Separate original list and cloned list.
    curr = head
    copy_head = head.next
    while curr is not None:
        clone = curr.next
        if clone is None:
            break
        curr.next = clone.next
        clone.next = clone.next.next if clone.next is not None else None
        curr = curr.next

    return copy_head


class TestCopyRandomList(unittest.TestCase):
    def test_standard_random_links(self) -> None:
        nodes = [Node(7), Node(13), Node(11), Node(10), Node(1)]
        for i in range(len(nodes) - 1):
            nodes[i].next = nodes[i + 1]
        nodes[1].random = nodes[0]
        nodes[2].random = nodes[4]
        nodes[3].random = nodes[2]
        nodes[4].random = nodes[0]

        cloned_head = copy_random_list(nodes[0])
        cloned_nodes: list[Node] = []
        curr = cloned_head
        while curr is not None:
            cloned_nodes.append(curr)
            curr = curr.next

        self.assertEqual([n.val for n in cloned_nodes], [7, 13, 11, 10, 1])
        for orig, clone in zip(nodes, cloned_nodes):
            self.assertIsNot(orig, clone)

        self.assertIsNone(cloned_nodes[0].random)
        self.assertIs(cloned_nodes[1].random, cloned_nodes[0])
        self.assertIs(cloned_nodes[2].random, cloned_nodes[4])
        self.assertIs(cloned_nodes[3].random, cloned_nodes[2])
        self.assertIs(cloned_nodes[4].random, cloned_nodes[0])

    def test_self_loop_and_empty(self) -> None:
        self.assertIsNone(copy_random_list(None))

        single = Node(42)
        single.random = single
        cloned = copy_random_list(single)
        self.assertIsNotNone(cloned)
        assert cloned is not None
        self.assertEqual(cloned.val, 42)
        self.assertIsNot(cloned, single)
        self.assertIs(cloned.random, cloned)


if __name__ == "__main__":
    unittest.main()
