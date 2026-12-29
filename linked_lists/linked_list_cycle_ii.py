"""Linked List Cycle II (Floyd's Cycle Detection).

Problem Statement:
    Given the `head` of a singly linked list, return the node where the cycle
    begins. If there is no cycle, return `None`.

Complexity:
    Time: O(n) where n is the number of nodes in the linked list.
    Space: O(1) auxiliary space using slow/fast pointers.
"""

from __future__ import annotations

from dataclasses import dataclass
import unittest


@dataclass(eq=False)
class ListNode:
    val: int
    next: ListNode | None = None


def detect_cycle(head: ListNode | None) -> ListNode | None:
    """Return the entry node of a cycle in the linked list, or `None`."""
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        assert slow is not None
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            entry = head
            while entry is not slow:
                assert entry is not None and slow is not None
                entry = entry.next
                slow = slow.next
            return entry

    return None


class TestDetectCycle(unittest.TestCase):
    def test_cycle_present(self) -> None:
        n1, n2, n3, n4 = ListNode(3), ListNode(2), ListNode(0), ListNode(-4)
        n1.next = n2
        n2.next = n3
        n3.next = n4
        n4.next = n2
        self.assertIs(detect_cycle(n1), n2)

    def test_self_cycle_at_head(self) -> None:
        head = ListNode(1)
        head.next = head
        self.assertIs(detect_cycle(head), head)

    def test_no_cycle_and_empty(self) -> None:
        a, b, c = ListNode(1), ListNode(2), ListNode(3)
        a.next = b
        b.next = c
        self.assertIsNone(detect_cycle(a))
        self.assertIsNone(detect_cycle(ListNode(9)))
        self.assertIsNone(detect_cycle(None))


if __name__ == "__main__":
    unittest.main()
