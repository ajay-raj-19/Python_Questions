"""Implement Queue using Stacks.

Problem Statement:
    Implement a first-in, first-out (FIFO) queue using only two stacks. The
    implemented queue should support `push`, `pop`, `peek`, and `empty`.

Complexity:
    Time: Amortized O(1) per operation (`push`, `pop`, `peek`, `empty`).
    Space: O(n) where n is the number of elements stored in the queue.
"""

from __future__ import annotations

import unittest


class MyQueue:
    """FIFO queue backed by two LIFO Python lists."""

    def __init__(self) -> None:
        self._in_stack: list[int] = []
        self._out_stack: list[int] = []

    def _shift(self) -> None:
        if not self._out_stack:
            while self._in_stack:
                self._out_stack.append(self._in_stack.pop())

    def push(self, x: int) -> None:
        """Push element `x` to the back of the queue."""
        self._in_stack.append(x)

    def pop(self) -> int:
        """Remove and return the element at the front of the queue."""
        self._shift()
        if not self._out_stack:
            raise IndexError("pop from empty queue")
        return self._out_stack.pop()

    def peek(self) -> int:
        """Return the element at the front of the queue without removing it."""
        self._shift()
        if not self._out_stack:
            raise IndexError("peek from empty queue")
        return self._out_stack[-1]

    def empty(self) -> bool:
        """Return True if the queue is empty."""
        return not self._in_stack and not self._out_stack


class TestMyQueue(unittest.TestCase):
    def test_standard_operations(self) -> None:
        q = MyQueue()
        self.assertTrue(q.empty())
        q.push(1)
        q.push(2)
        self.assertEqual(q.peek(), 1)
        self.assertEqual(q.pop(), 1)
        self.assertFalse(q.empty())
        q.push(3)
        self.assertEqual(q.pop(), 2)
        self.assertEqual(q.pop(), 3)
        self.assertTrue(q.empty())

    def test_empty_errors(self) -> None:
        q = MyQueue()
        with self.assertRaises(IndexError):
            q.pop()
        with self.assertRaises(IndexError):
            q.peek()


if __name__ == "__main__":
    unittest.main()
