"""Encode and Decode Strings.

Problem Statement:
    Design an algorithm to encode a list of strings to a single string and
    decode that single string back to the original list of strings. The encoded
    format must safely handle arbitrary characters including delimiters, spaces,
    digits, and empty strings.

Complexity:
    Time: O(N) for both `encode` and `decode`, where N is the total number of
          characters across all strings.
    Space: O(N) for the encoded string / decoded list of strings.
"""

from __future__ import annotations

import unittest


def encode(strs: list[str]) -> str:
    """Encode a list of strings using length-prefixed framing (`<len>#<str>`)."""
    return "".join(f"{len(s)}#{s}" for s in strs)


def decode(encoded: str) -> list[str]:
    """Decode a length-prefixed string back into the original list of strings."""
    result: list[str] = []
    idx = 0
    n = len(encoded)

    while idx < n:
        sep = encoded.find("#", idx)
        if sep == -1:
            raise ValueError("invalid encoded payload: missing length delimiter")
        length = int(encoded[idx:sep])
        start = sep + 1
        end = start + length
        if end > n:
            raise ValueError("invalid encoded payload: truncated string")
        result.append(encoded[start:end])
        idx = end

    return result


class TestEncodeDecodeStrings(unittest.TestCase):
    def test_standard_cases(self) -> None:
        words = ["lint", "code", "love", "you"]
        self.assertEqual(decode(encode(words)), words)

    def test_delimiters_digits_and_unicode(self) -> None:
        words = ["4#abc", "##12#3", "", "hello\nworld", "a#b#c", "🚀"]
        self.assertEqual(decode(encode(words)), words)

    def test_empty_list_and_invalid_payload(self) -> None:
        self.assertEqual(decode(encode([])), [])
        self.assertEqual(decode(encode(["", ""])), ["", ""])
        with self.assertRaises(ValueError):
            decode("5#ab")


if __name__ == "__main__":
    unittest.main()
