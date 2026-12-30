"""Valid Parenthesis String.

Problem Statement:
    Given a string `s` containing only `'('`, `')'`, and `'*'`, where `'*'` can
    act as `'('`, `')'`, or an empty string `""`, return True if `s` can form a
    valid balanced parenthesis string.

Complexity:
    Time: O(n) where n is len(s) tracking min/max open parenthesis counts.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def check_valid_string(s: str) -> bool:
    """Return True if `s` with wildcards `'*'` can represent balanced parens."""
    low = 0
    high = 0

    for ch in s:
        if ch == "(":
            low += 1
            high += 1
        elif ch == ")":
            low -= 1
            high -= 1
        elif ch == "*":
            low -= 1
            high += 1
        else:
            raise ValueError(f"unexpected character: {ch!r}")

        if high < 0:
            return False
        if low < 0:
            low = 0

    return low == 0


class TestValidParenthesisString(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertTrue(check_valid_string("()"))
        self.assertTrue(check_valid_string("(*)"))
        self.assertTrue(check_valid_string("(*))"))
        self.assertFalse(check_valid_string("(*)))"))

    def test_unbalanced_and_empty(self) -> None:
        self.assertFalse(check_valid_string("((("))
        self.assertFalse(check_valid_string(")("))
        self.assertTrue(check_valid_string("***"))
        self.assertTrue(check_valid_string(""))

    def test_invalid_char_raises(self) -> None:
        with self.assertRaises(ValueError):
            check_valid_string("(a)")


if __name__ == "__main__":
    unittest.main()
