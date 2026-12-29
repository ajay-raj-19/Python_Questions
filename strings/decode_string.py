"""Decode String.

Problem Statement:
    Given an encoded string formatted with `k[encoded_string]` where
    `encoded_string` inside the square brackets is repeated `k` times (`k` is a
    positive integer), return the decoded string. Nested encodings are allowed.

Complexity:
    Time: O(M) where M is the length of the decoded output string.
    Space: O(M) for the stack frames and decoded string builder.
"""

from __future__ import annotations

import unittest


def decode_string(s: str) -> str:
    """Decode `k[...]` nested string repetitions in `s`."""
    stack: list[tuple[list[str], int]] = []
    current_chars: list[str] = []
    current_num = 0

    for ch in s:
        if ch.isdigit():
            current_num = current_num * 10 + int(ch)
        elif ch == "[":
            stack.append((current_chars, current_num))
            current_chars = []
            current_num = 0
        elif ch == "]":
            if not stack:
                raise ValueError("unmatched closing bracket ']'")
            prev_chars, repeat = stack.pop()
            current_chars = prev_chars + current_chars * repeat
        else:
            current_chars.append(ch)

    if stack:
        raise ValueError("unclosed opening bracket '['")
    return "".join(current_chars)


class TestDecodeString(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(decode_string("3[a]2[bc]"), "aaabcbc")
        self.assertEqual(decode_string("3[a2[c]]"), "accaccacc")
        self.assertEqual(decode_string("2[abc]3[cd]ef"), "abcabccdcdcdef")

    def test_multi_digit_and_empty(self) -> None:
        self.assertEqual(decode_string("10[a]"), "aaaaaaaaaa")
        self.assertEqual(decode_string("plain"), "plain")
        self.assertEqual(decode_string(""), "")

    def test_unbalanced_brackets_raise(self) -> None:
        with self.assertRaises(ValueError):
            decode_string("3[a")
        with self.assertRaises(ValueError):
            decode_string("a]")


if __name__ == "__main__":
    unittest.main()
