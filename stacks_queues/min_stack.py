"""Min Stack.

Problem Statement:
    Design a stack that supports push, pop, top, and retrieving the minimum
    element in constant O(1) time.

Complexity:
    Time: O(1) for every operation (`push`, `pop`, `top`, `get_min`).
    Space: O(n) where n is the number of elements currently in the stack.
"""

from __future__ import annotations

import unittest


class MinStack:
    """Stack supporting constant-time minimum queries."""

    def __init__(self) -> None:
        self._stack: list[tuple[int, int]] = []

    def push(self, val: int) -> None:
        """Push `val` onto the stack and record the running minimum."""
        current_min = val if not self._stack else min(val, self._stack[-1][1])
        self._stack.append((val, current_min))

    def pop(self) -> int:
        """Remove and return the top element of the stack."""
        if not self._stack:
            raise IndexError("pop from empty MinStack")
        val, _ = self._stack.pop()
        return val

    def top(self) -> int:
        """Return the top element without removing it."""
        if not self._stack:
            raise IndexError("top from empty MinStack")
        return self._stack[-1][0]

    def get_min(self) -> int:
        """Return the minimum element currently in the stack."""
        if not self._stack:
            raise IndexError("get_min from empty MinStack")
        return self._stack[-1][1]


class TestMinStack(unittest.TestCase):
    def test_standard_operations(self) -> None:
        stack = MinStack()
        stack.push(-2)
        stack.push(0)
        stack.push(-3)
        self.assertEqual(stack.get_min(), -3)
        self.assertEqual(stack.pop(), -3)
        self.assertEqual(stack.top(), 0)
        self.assertEqual(stack.get_min(), -2)

    def test_duplicate_minimums(self) -> None:
        stack = MinStack()
        stack.push(2)
        stack.push(1)
        stack.push(1)
        self.assertEqual(stack.get_min(), 1)
        stack.pop()
        self.assertEqual(stack.get_min(), 1)
        stack.pop()
        self.assertEqual(stack.get_min(), 2)

    def test_empty_stack_errors(self) -> None:
        stack = MinStack()
        with self.assertRaises(IndexError):
            stack.pop()
        with self.assertRaises(IndexError):
            stack.top()
        with self.assertRaises(IndexError):
            stack.get_min()


if __name__ == "__main__":
    unittest.main()
