"""Merge Two Sorted Lists (Iterative Dummy-Head Merge).

Problem Statement:
    Given the heads of two singly linked lists `list1` and `list2` sorted in
    non-decreasing order, merge them into a single sorted linked list by
    splicing together the existing nodes and return the head of the merged
    list.

Complexity:
    Time: O(n + m), where n and m are the lengths of `list1` and `list2`.
    Space: O(1) auxiliary space, since nodes are re-linked in place.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional
import unittest


@dataclass
class ListNode:
    val: int = 0
    next: Optional[ListNode] = None


def merge_two_sorted_lists(
    list1: Optional[ListNode],
    list2: Optional[ListNode],
) -> Optional[ListNode]:
    """Merge two sorted singly linked lists and return the merged head."""
    dummy = ListNode()
    tail = dummy

    a, b = list1, list2
    while a is not None and b is not None:
        if a.val <= b.val:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next

    tail.next = a if a is not None else b
    return dummy.next


def build_linked_list(values: list[int]) -> Optional[ListNode]:
    """Build a singly linked list from a Python list."""
    dummy = ListNode()
    curr = dummy
    for value in values:
        curr.next = ListNode(value)
        curr = curr.next
    return dummy.next


def linked_list_to_list(head: Optional[ListNode]) -> list[int]:
    """Convert a singly linked list into a Python list."""
    result: list[int] = []
    curr = head
    while curr is not None:
        result.append(curr.val)
        curr = curr.next
    return result


class TestMergeTwoSortedLists(unittest.TestCase):
    def test_standard_merge(self) -> None:
        l1 = build_linked_list([1, 2, 4])
        l2 = build_linked_list([1, 3, 4])
        self.assertEqual(linked_list_to_list(merge_two_sorted_lists(l1, l2)), [1, 1, 2, 3, 4, 4])

    def test_empty_lists(self) -> None:
        self.assertIsNone(merge_two_sorted_lists(None, None))
        l1 = build_linked_list([1, 2, 3])
        self.assertEqual(linked_list_to_list(merge_two_sorted_lists(l1, None)), [1, 2, 3])
        l2 = build_linked_list([0])
        self.assertEqual(linked_list_to_list(merge_two_sorted_lists(None, l2)), [0])

    def test_single_elements_and_negatives(self) -> None:
        l1 = build_linked_list([-10, -3, 0, 5])
        l2 = build_linked_list([-5, -3, 2])
        self.assertEqual(
            linked_list_to_list(merge_two_sorted_lists(l1, l2)),
            [-10, -5, -3, -3, 0, 2, 5],
        )
        self.assertEqual(
            linked_list_to_list(merge_two_sorted_lists(ListNode(2), ListNode(1))),
            [1, 2],
        )

    def test_unequal_lengths_and_disjoint(self) -> None:
        l1 = build_linked_list([1, 2, 3])
        l2 = build_linked_list([10, 20, 30, 40, 50])
        self.assertEqual(
            linked_list_to_list(merge_two_sorted_lists(l1, l2)),
            [1, 2, 3, 10, 20, 30, 40, 50],
        )

    def test_reuses_existing_nodes(self) -> None:
        n1 = ListNode(1)
        n2 = ListNode(2)
        head = merge_two_sorted_lists(n1, n2)
        self.assertIs(head, n1)
        assert head is not None
        self.assertIs(head.next, n2)


if __name__ == "__main__":
    unittest.main()
