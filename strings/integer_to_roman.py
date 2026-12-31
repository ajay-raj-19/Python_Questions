"""Integer to Roman.

Problem Statement:
    Given an integer `num` in the range `1 <= num <= 3999`, convert it to a
    Roman numeral string using standard subtractive notation.

Complexity:
    Time: O(1) — bounded by at most 13 numeral symbols and fixed max value 3999.
    Space: O(1) auxiliary space.
"""

from __future__ import annotations

import unittest

ROMAN_NUMERALS: tuple[tuple[int, str], ...] = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)


def int_to_roman(num: int) -> str:
    """Convert an integer in `[1, 3999]` into a Roman numeral."""
    if num < 1 or num > 3999:
        raise ValueError("num must be between 1 and 3999 inclusive")

    parts: list[str] = []
    remaining = num
    for value, symbol in ROMAN_NUMERALS:
        if remaining == 0:
            break
        count, remaining = divmod(remaining, value)
        if count:
            parts.append(symbol * count)
    return "".join(parts)


class TestIntToRoman(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(int_to_roman(3), "III")
        self.assertEqual(int_to_roman(58), "LVIII")
        self.assertEqual(int_to_roman(1994), "MCMXCIV")
        self.assertEqual(int_to_roman(3749), "MMMDCCXLIX")

    def test_boundaries_and_invalid(self) -> None:
        self.assertEqual(int_to_roman(1), "I")
        self.assertEqual(int_to_roman(3999), "MMMCMXCIX")
        with self.assertRaises(ValueError):
            int_to_roman(0)
        with self.assertRaises(ValueError):
            int_to_roman(4000)


if __name__ == "__main__":
    unittest.main()
