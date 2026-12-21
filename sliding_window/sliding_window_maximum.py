"""Sliding Window Maximum.

Problem Statement:
    Given an integer array `nums` and a sliding window of size `k` moving from
    left to right one position at a time, return the maximum value inside each
    window position.

Complexity:
    Time: O(n) where n is the length of `nums` (each index enters and leaves the deque at most once).
    Space: O(k) for the monotonic deque (excluding the output list).
"""

from __future__ import annotations

from collections import deque
import unittest


def max_sliding_window(nums: list[int], k: int) -> list[int]:
    """Return the maximum element for every contiguous subarray of length `k`."""
    if not nums or k <= 0:
        return []
    if k > len(nums):
        return []

    window: deque[int] = deque()
    result: list[int] = []

    for i, value in enumerate(nums):
        while window and window[0] <= i - k:
            window.popleft()
        while window and nums[window[-1]] <= value:
            window.pop()
        window.append(i)
        if i >= k - 1:
            result.append(nums[window[0]])

    return result


class TestMaxSlidingWindow(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(
            max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3),
            [3, 3, 5, 5, 6, 7],
        )
        self.assertEqual(max_sliding_window([1], 1), [1])

    def test_empty_and_invalid_k(self) -> None:
        self.assertEqual(max_sliding_window([], 3), [])
        self.assertEqual(max_sliding_window([1, 2, 3], 0), [])
        self.assertEqual(max_sliding_window([1, 2, 3], 4), [])

    def test_window_size_one_and_full_array(self) -> None:
        self.assertEqual(max_sliding_window([4, -2, 7, 0], 1), [4, -2, 7, 0])
        self.assertEqual(max_sliding_window([4, -2, 7, 0], 4), [7])

    def test_monotonic_and_duplicates(self) -> None:
        self.assertEqual(max_sliding_window([5, 4, 3, 2, 1], 2), [5, 4, 3, 2])
        self.assertEqual(max_sliding_window([1, 2, 3, 4, 5], 2), [2, 3, 4, 5])
        self.assertEqual(max_sliding_window([2, 2, 2, 2], 3), [2, 2])

    def test_all_negative_values(self) -> None:
        self.assertEqual(max_sliding_window([-7, -8, -1, -5, -2], 2), [-7, -1, -1, -2])


if __name__ == "__main__":
    unittest.main()
