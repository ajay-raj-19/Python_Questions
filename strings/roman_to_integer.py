"""Roman to Integer.

Problem Statement:
    Given a valid Roman numeral string `s`, convert it to its integer value.

Complexity:
    Time: O(n) where n is len(s).
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest

ROMAN_VALUES: dict[str, int] = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def roman_to_int(s: str) -> int:
    """Convert Roman numeral string `s` to its integer value."""
    if not s:
        raise ValueError("Roman numeral string must not be empty")

    total = 0
    prev = 0

    for ch in reversed(s):
        val = ROMAN_VALUES.get(ch)
        if val is None:
            raise ValueError(f"invalid Roman numeral character: {ch!r}")
        if val < prev:
            total -= val
        else:
            total += val
            prev = val

    return total


class TestRomanToInt(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(roman_to_int("III"), 3)
        self.assertEqual(roman_to_int("LVIII"), 58)
        self.assertEqual(roman_to_int("MCMXCIV"), 1994)
        self.assertEqual(roman_to_int("MMMCMXCIX"), 3999)

    def test_subtractive_pairs_and_errors(self) -> None:
        self.assertEqual(roman_to_int("IV"), 4)
        self.assertEqual(roman_to_int("IX"), 9)
        self.assertEqual(roman_to_int("XL"), 40)
        self.assertEqual(roman_to_int("CD"), 400)
        with self.assertRaises(ValueError):
            roman_to_int("")
        with self.assertRaises(ValueError):
            roman_to_int("XA")


if __name__ == "__main__":
    unittest.main()
