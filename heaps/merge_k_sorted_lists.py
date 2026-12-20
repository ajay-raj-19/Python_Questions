"""Merge k Sorted Lists (Min-Heap).

Problem Statement:
    Given an array of `k` sorted singly linked lists, merge all of them into
    one sorted singly linked list and return its head. A min-heap of size at
    most `k` always yields the next smallest node efficiently.

Complexity:
    Time: O(N log k), where N is the total number of nodes across all lists
          and k is the number of non-empty lists.
    Space: O(k) auxiliary space for the min-heap.
"""

from __future__ import annotations

import heapq
import unittest
from dataclasses import dataclass


@dataclass
class ListNode:
    val: int
    next: ListNode | None = None


def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    """Merge k sorted linked lists into a single sorted linked list."""
    heap: list[tuple[int, int, ListNode]] = []
    for idx, head in enumerate(lists):
        if head is not None:
            heapq.heappush(heap, (head.val, idx, head))

    dummy = ListNode(0)
    tail = dummy

    while heap:
        _, idx, node = heapq.heappop(heap)
        tail.next = node
        tail = tail.next
        if node.next is not None:
            heapq.heappush(heap, (node.next.val, idx, node.next))

    tail.next = None
    return dummy.next


def build_linked_list(values: list[int]) -> ListNode | None:
    """Helper to convert a Python list into a singly linked list."""
    dummy = ListNode(0)
    curr = dummy
    for val in values:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next


def linked_list_to_list(head: ListNode | None) -> list[int]:
    """Helper to convert a singly linked list back into a Python list."""
    result: list[int] = []
    curr = head
    while curr is not None:
        result.append(curr.val)
        curr = curr.next
    return result


class TestMergeKSortedLists(unittest.TestCase):
    def test_standard_merge(self) -> None:
        lists = [
            build_linked_list([1, 4, 5]),
            build_linked_list([1, 3, 4]),
            build_linked_list([2, 6]),
        ]
        self.assertEqual(linked_list_to_list(merge_k_lists(lists)), [1, 1, 2, 3, 4, 4, 5, 6])

    def test_empty_inputs(self) -> None:
        self.assertIsNone(merge_k_lists([]))
        self.assertIsNone(merge_k_lists([None, None]))

    def test_single_list_and_single_elements(self) -> None:
        self.assertEqual(
            linked_list_to_list(merge_k_lists([build_linked_list([1, 2, 3])])),
            [1, 2, 3],
        )
        self.assertEqual(
            linked_list_to_list(
                merge_k_lists([build_linked_list([3]), build_linked_list([1]), build_linked_list([2])])
            ),
            [1, 2, 3],
        )

    def test_negative_and_duplicate_values_with_empty_lists(self) -> None:
        lists = [
            None,
            build_linked_list([-5, -2, 0, 0]),
            build_linked_list([-10, -2, 4]),
            None,
            build_linked_list([-2, 4, 4]),
        ]
        self.assertEqual(
            linked_list_to_list(merge_k_lists(lists)),
            [-10, -5, -2, -2, -2, 0, 0, 4, 4, 4],
        )


if __name__ == "__main__":
    unittest.main()
