"""Valid Parentheses.

Problem Statement:
    Given a string `s` containing only the characters '(', ')', '{', '}',
    '[' and ']', determine if the input string is valid: every open bracket
    must be closed by the same type of bracket in the correct order.

Complexity:
    Time: O(n) where n is the length of `s`.
    Space: O(n) in the worst case for the stack of opening brackets.
"""

from __future__ import annotations

import unittest

_CLOSING_TO_OPENING: dict[str, str] = {
    ")": "(",
    "]": "[",
    "}": "{",
}


def is_valid_parentheses(s: str) -> bool:
    """Return True if all brackets in s are properly balanced and nested."""
    stack: list[str] = []
    for char in s:
        if char in _CLOSING_TO_OPENING:
            if not stack or stack.pop() != _CLOSING_TO_OPENING[char]:
                return False
        else:
            stack.append(char)
    return not stack


class TestIsValidParentheses(unittest.TestCase):
    def test_valid_cases(self) -> None:
        self.assertTrue(is_valid_parentheses("()"))
        self.assertTrue(is_valid_parentheses("()[]{}"))
        self.assertTrue(is_valid_parentheses("{[()]}"))

    def test_invalid_cases(self) -> None:
        self.assertFalse(is_valid_parentheses("(]"))
        self.assertFalse(is_valid_parentheses("([)]"))
        self.assertFalse(is_valid_parentheses("((("))
        self.assertFalse(is_valid_parentheses(")))"))

    def test_empty_and_single_character(self) -> None:
        self.assertTrue(is_valid_parentheses(""))
        self.assertFalse(is_valid_parentheses("("))
        self.assertFalse(is_valid_parentheses("}"))


if __name__ == "__main__":
    unittest.main()
