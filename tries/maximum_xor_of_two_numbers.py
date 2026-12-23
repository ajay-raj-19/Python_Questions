"""Maximum XOR of Two Numbers in an Array (Bitwise Trie).

Problem Statement:
    Given an integer array `nums` of non-negative integers, return the maximum
    result of `nums[i] XOR nums[j]`, where `0 <= i <= j < len(nums)`.

Complexity:
    Time: O(n * B) where n is len(nums) and B = 32 bits.
    Space: O(n * B) for the bitwise trie nodes.
"""

from __future__ import annotations

import unittest


def find_maximum_xor(nums: list[int]) -> int:
    """Return the maximum bitwise XOR of any pair in `nums`."""
    if len(nums) < 2:
        return 0

    max_val = max(nums)
    bit_len = max_val.bit_length()
    if bit_len == 0:
        return 0

    root: dict[int, dict] = {}
    best = 0

    for num in nums:
        insert_node = root
        query_node = root
        current_xor = 0

        for shift in range(bit_len - 1, -1, -1):
            bit = (num >> shift) & 1
            if bit not in insert_node:
                insert_node[bit] = {}
            insert_node = insert_node[bit]

            toggled = 1 - bit
            if toggled in query_node:
                current_xor |= 1 << shift
                query_node = query_node[toggled]
            else:
                query_node = query_node[bit]

        if current_xor > best:
            best = current_xor

    return best


class TestMaximumXOR(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(find_maximum_xor([3, 10, 5, 25, 2, 8]), 28)
        self.assertEqual(
            find_maximum_xor([14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70]),
            127,
        )

    def test_edge_cases(self) -> None:
        self.assertEqual(find_maximum_xor([]), 0)
        self.assertEqual(find_maximum_xor([42]), 0)
        self.assertEqual(find_maximum_xor([0, 0, 0]), 0)
        self.assertEqual(find_maximum_xor([8, 8]), 0)
        self.assertEqual(find_maximum_xor([0, 15]), 15)


if __name__ == "__main__":
    unittest.main()
