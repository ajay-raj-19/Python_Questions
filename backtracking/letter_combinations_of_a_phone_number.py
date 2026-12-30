"""Letter Combinations of a Phone Number.

Problem Statement:
    Given a string `digits` containing digits from `'2'` to `'9'` inclusive,
    return all possible letter combinations that the number could represent on a
    telephone keypad, in any order. Return `[]` if `digits` is empty.

Complexity:
    Time: O(4^n * n) where n is len(digits) (at most 4 letters per digit).
    Space: O(n) for the recursion stack and current character buffer.
"""

from __future__ import annotations

import unittest

KEYPAD: dict[str, str] = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz",
}


def letter_combinations(digits: str) -> list[str]:
    """Return all keypad letter combinations for `digits`."""
    if not digits:
        return []

    for ch in digits:
        if ch not in KEYPAD:
            raise ValueError(f"unsupported keypad digit: {ch!r}")

    results: list[str] = []
    path: list[str] = []

    def backtrack(idx: int) -> None:
        if idx == len(digits):
            results.append("".join(path))
            return
        for letter in KEYPAD[digits[idx]]:
            path.append(letter)
            backtrack(idx + 1)
            path.pop()

    backtrack(0)
    return results


class TestLetterCombinations(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(
            sorted(letter_combinations("23")),
            sorted(["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]),
        )
        self.assertEqual(letter_combinations("2"), ["a", "b", "c"])

    def test_four_letter_digit_and_empty(self) -> None:
        self.assertEqual(letter_combinations(""), [])
        self.assertEqual(len(letter_combinations("79")), 16)

    def test_invalid_digit_raises(self) -> None:
        with self.assertRaises(ValueError):
            letter_combinations("21")
        with self.assertRaises(ValueError):
            letter_combinations("0")


if __name__ == "__main__":
    unittest.main()
