"""Reorder List.

Problem Statement:
    Given the `head` of a singly linked list `L0 -> L1 -> ... -> Ln-1 -> Ln`,
    reorder it in-place to `L0 -> Ln -> L1 -> Ln-1 -> L2 -> Ln-2 -> ...`.

Complexity:
    Time: O(n) where n is the number of nodes in the linked list.
    Space: O(1) auxiliary space (find middle, reverse second half, merge).
"""

from __future__ import annotations

from dataclasses import dataclass
import unittest


@dataclass
class ListNode:
    val: int = 0
    next: ListNode | None = None


def reorder_list(head: ListNode | None) -> ListNode | None:
    """Reorder the singly linked list in-place and return its head."""
    if head is None or head.next is None:
        return head

    slow = head
    fast = head
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next  # type: ignore[assignment]
        fast = fast.next.next

    # Split and reverse the second half.
    second = slow.next
    slow.next = None
    prev: ListNode | None = None
    while second is not None:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt

    # Interleave the first half and reversed second half.
    first = head
    second = prev
    while second is not None:
        nxt1 = first.next
        nxt2 = second.next
        first.next = second
        second.next = nxt1
        first = nxt1  # type: ignore[assignment]
        second = nxt2

    return head


def from_list(values: list[int]) -> ListNode | None:
    """Build a singly linked list from a list of integers."""
    dummy = ListNode()
    tail = dummy
    for val in values:
        tail.next = ListNode(val)
        tail = tail.next
    return dummy.next


def to_list(head: ListNode | None) -> list[int]:
    """Convert a singly linked list to a list of integers."""
    result: list[int] = []
    current = head
    while current is not None:
        result.append(current.val)
        current = current.next
    return result


class TestReorderList(unittest.TestCase):
    def test_even_length(self) -> None:
        head = from_list([1, 2, 3, 4])
        self.assertEqual(to_list(reorder_list(head)), [1, 4, 2, 3])

    def test_odd_length(self) -> None:
        head = from_list([1, 2, 3, 4, 5])
        self.assertEqual(to_list(reorder_list(head)), [1, 5, 2, 4, 3])

    def test_short_and_empty_lists(self) -> None:
        self.assertIsNone(reorder_list(None))
        self.assertEqual(to_list(reorder_list(from_list([10]))), [10])
        self.assertEqual(to_list(reorder_list(from_list([10, 20]))), [10, 20])


if __name__ == "__main__":
    unittest.main()
