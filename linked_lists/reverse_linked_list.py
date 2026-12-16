"""Reverse Linked List.

Problem Statement:
    Given the `head` of a singly linked list, reverse the list and return
    the reversed list's new head.

Complexity:
    Time: O(n) where n is the number of nodes in the linked list.
    Space: O(1) auxiliary space for the iterative pointer reversal.
"""

from __future__ import annotations

from dataclasses import dataclass
import unittest


@dataclass
class ListNode:
    val: int = 0
    next: ListNode | None = None


def reverse_linked_list(head: ListNode | None) -> ListNode | None:
    """Iteratively reverse a singly linked list and return the new head."""
    previous: ListNode | None = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node
    return previous


def from_list(values: list[int]) -> ListNode | None:
    """Build a singly linked list from a Python list of integers."""
    dummy = ListNode()
    tail = dummy
    for val in values:
        tail.next = ListNode(val)
        tail = tail.next
    return dummy.next


def to_list(head: ListNode | None) -> list[int]:
    """Convert a singly linked list back into a Python list of integers."""
    result: list[int] = []
    current = head
    while current is not None:
        result.append(current.val)
        current = current.next
    return result


class TestReverseLinkedList(unittest.TestCase):
    def test_multiple_nodes(self) -> None:
        head = from_list([1, 2, 3, 4, 5])
        self.assertEqual(to_list(reverse_linked_list(head)), [5, 4, 3, 2, 1])

    def test_two_nodes(self) -> None:
        head = from_list([1, 2])
        self.assertEqual(to_list(reverse_linked_list(head)), [2, 1])

    def test_duplicates_and_negatives(self) -> None:
        head = from_list([-1, 0, -1, 3])
        self.assertEqual(to_list(reverse_linked_list(head)), [3, -1, 0, -1])

    def test_single_node(self) -> None:
        head = from_list([42])
        self.assertEqual(to_list(reverse_linked_list(head)), [42])

    def test_empty_list(self) -> None:
        self.assertIsNone(reverse_linked_list(None))


if __name__ == "__main__":
    unittest.main()
