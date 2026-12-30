"""Remove Nth Node From End of List.

Problem Statement:
    Given the `head` of a singly linked list, remove the `n`-th node from the
    end of the list and return its head in one pass.

Complexity:
    Time: O(L) where L is the length of the linked list.
    Space: O(1) auxiliary space using two pointers spaced `n` apart.
"""

from __future__ import annotations

from dataclasses import dataclass
import unittest


@dataclass
class ListNode:
    val: int = 0
    next: ListNode | None = None


def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    """Remove the `n`-th node from the end of the list and return new head."""
    if n <= 0:
        raise ValueError("n must be positive")
    if head is None:
        raise ValueError("list is shorter than n")

    dummy = ListNode(0, head)
    fast: ListNode | None = dummy
    slow: ListNode | None = dummy

    for _ in range(n + 1):
        if fast is None:
            raise ValueError("n exceeds list length")
        fast = fast.next

    while fast is not None:
        assert slow is not None
        slow = slow.next
        fast = fast.next

    assert slow is not None and slow.next is not None
    slow.next = slow.next.next
    return dummy.next


def from_list(values: list[int]) -> ListNode | None:
    """Build a singly linked list from a Python list."""
    dummy = ListNode()
    tail = dummy
    for val in values:
        tail.next = ListNode(val)
        tail = tail.next
    return dummy.next


def to_list(head: ListNode | None) -> list[int]:
    """Convert a singly linked list into a Python list."""
    out: list[int] = []
    curr = head
    while curr is not None:
        out.append(curr.val)
        curr = curr.next
    return out


class TestRemoveNthFromEnd(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(to_list(remove_nth_from_end(from_list([1, 2, 3, 4, 5]), 2)), [1, 2, 3, 5])
        self.assertEqual(to_list(remove_nth_from_end(from_list([1, 2]), 1)), [1])
        self.assertEqual(to_list(remove_nth_from_end(from_list([1, 2]), 2)), [2])

    def test_single_node_and_errors(self) -> None:
        self.assertIsNone(remove_nth_from_end(from_list([1]), 1))
        with self.assertRaises(ValueError):
            remove_nth_from_end(from_list([1, 2]), 3)
        with self.assertRaises(ValueError):
            remove_nth_from_end(None, 1)


if __name__ == "__main__":
    unittest.main()
