"""Restore IP Addresses.

Problem Statement:
    Given a string `s` containing only digits, return all possible valid IPv4
    addresses that can be formed by inserting dots into `s` without reordering
    or removing any digits. Each segment must be between `0` and `255` with no
    leading zeroes (except `"0"` itself).

Complexity:
    Time: O(1) — at most 3^4 = 81 segment combinations since valid IPv4 length <= 12.
    Space: O(1) auxiliary space for the 4-segment recursion stack.
"""

from __future__ import annotations

import unittest


def restore_ip_addresses(s: str) -> list[str]:
    """Return all valid IPv4 addresses constructible from digit string `s`."""
    n = len(s)
    if n < 4 or n > 12 or not s.isdigit():
        return []

    results: list[str] = []
    parts: list[str] = []

    def backtrack(idx: int) -> None:
        if len(parts) == 4:
            if idx == n:
                results.append(".".join(parts))
            return

        remaining_segs = 4 - len(parts)
        remaining_chars = n - idx
        if remaining_chars < remaining_segs or remaining_chars > remaining_segs * 3:
            return

        for length in range(1, min(3, remaining_chars) + 1):
            segment = s[idx : idx + length]
            if length > 1 and segment[0] == "0":
                break
            if int(segment) > 255:
                break
            parts.append(segment)
            backtrack(idx + length)
            parts.pop()

    backtrack(0)
    return results


class TestRestoreIPAddresses(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(
            sorted(restore_ip_addresses("25525511135")),
            sorted(["255.255.11.135", "255.255.111.35"]),
        )
        self.assertEqual(restore_ip_addresses("0000"), ["0.0.0.0"])
        self.assertEqual(
            sorted(restore_ip_addresses("101023")),
            sorted(["1.0.10.23", "1.0.102.3", "10.1.0.23", "10.10.2.3", "101.0.2.3"]),
        )

    def test_invalid_or_out_of_length(self) -> None:
        self.assertEqual(restore_ip_addresses("111"), [])
        self.assertEqual(restore_ip_addresses("1" * 13), [])
        self.assertEqual(restore_ip_addresses("99999999"), ["99.99.99.99"])
        self.assertEqual(restore_ip_addresses("999999999"), [])


if __name__ == "__main__":
    unittest.main()
