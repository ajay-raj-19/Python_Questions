"""Add Two Numbers (Linked List Digit Addition).

Problem Statement:
    Given two non-empty singly linked lists `l1` and `l2` representing two
    non-negative integers whose digits are stored in reverse order (one digit
    per node), add the two numbers and return the sum as a reverse-order
    linked list.

Complexity:
    Time: O(max(m, n)) where m and n are the lengths of `l1` and `l2`.
    Space: O(max(m, n)) for the output linked list (O(1) extra workspace).
"""

from __future__ import annotations

from dataclasses import dataclass
import unittest


@dataclass
class ListNode:
    val: int = 0
    next: ListNode | None = None


def add_two_numbers(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    """Return the reverse-digit sum of `l1` and `l2` as a new linked list."""
    dummy = ListNode()
    tail = dummy
    carry = 0

    while l1 is not None or l2 is not None or carry:
        v1 = l1.val if l1 is not None else 0
        v2 = l2.val if l2 is not None else 0
        carry, digit = divmod(v1 + v2 + carry, 10)
        tail.next = ListNode(digit)
        tail = tail.next
        l1 = l1.next if l1 is not None else None
        l2 = l2.next if l2 is not None else None

    return dummy.next


def from_list(values: list[int]) -> ListNode | None:
    """Build a singly linked list from a list of integers."""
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


class TestAddTwoNumbers(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(
            to_list(add_two_numbers(from_list([2, 4, 3]), from_list([5, 6, 4]))),
            [7, 0, 8],
        )
        self.assertEqual(
            to_list(add_two_numbers(from_list([0]), from_list([0]))),
            [0],
        )

    def test_carry_propagation_and_different_lengths(self) -> None:
        self.assertEqual(
            to_list(
                add_two_numbers(
                    from_list([9, 9, 9, 9, 9, 9, 9]),
                    from_list([9, 9, 9, 9]),
                )
            ),
            [8, 9, 9, 9, 0, 0, 0, 1],
        )
        self.assertIsNone(add_two_numbers(None, None))


if __name__ == "__main__":
    unittest.main()
