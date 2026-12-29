"""Valid Palindrome.

Problem Statement:
    Given a string `s`, return True if it is a palindrome after converting all
    uppercase letters to lowercase and removing all non-alphanumeric
    characters, or False otherwise.

Complexity:
    Time: O(n) where n is len(s) using converging two pointers.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest


def is_palindrome(s: str) -> bool:
    """Return True if `s` is an alphanumeric case-insensitive palindrome."""
    left, right = 0, len(s) - 1

    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1

    return True


class TestValidPalindrome(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(is_palindrome("race a car"))
        self.assertTrue(is_palindrome(" "))

    def test_digits_and_empty(self) -> None:
        self.assertTrue(is_palindrome("1a2b2a1"))
        self.assertFalse(is_palindrome("0P"))
        self.assertTrue(is_palindrome(""))
        self.assertTrue(is_palindrome("!!!"))


if __name__ == "__main__":
    unittest.main()
