"""Top K Frequent Elements.

Problem Statement:
    Given an integer array `nums` and an integer `k`, return the `k` most
    frequent elements. You may return the answer in any order (this
    implementation returns elements ordered from highest to lowest frequency).

Complexity:
    Time: O(n log k), where n is len(nums) and k is the number of elements to return.
    Space: O(n) for the frequency map and O(k) for the min-heap.
"""

from __future__ import annotations

from collections import Counter
import heapq
import unittest


def top_k_frequent_elements(nums: list[int], k: int) -> list[int]:
    """Return the `k` most frequent elements in `nums` using a min-heap."""
    if not nums or k <= 0:
        return []

    counts = Counter(nums)
    min_heap: list[tuple[int, int]] = []

    for value, freq in counts.items():
        if len(min_heap) < k:
            heapq.heappush(min_heap, (freq, value))
        elif freq > min_heap[0][0]:
            heapq.heappushpop(min_heap, (freq, value))

    result: list[int] = []
    while min_heap:
        _, value = heapq.heappop(min_heap)
        result.append(value)

    result.reverse()
    return result


class TestTopKFrequentElements(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(top_k_frequent_elements([1, 1, 1, 2, 2, 3], 2), [1, 2])
        self.assertCountEqual(
            top_k_frequent_elements([4, 1, -1, 2, -1, 2, 3], 2),
            [-1, 2],
        )

    def test_empty_and_non_positive_k(self) -> None:
        self.assertEqual(top_k_frequent_elements([], 2), [])
        self.assertEqual(top_k_frequent_elements([1, 2, 3], 0), [])
        self.assertEqual(top_k_frequent_elements([1, 2, 3], -1), [])

    def test_single_element_and_duplicates(self) -> None:
        self.assertEqual(top_k_frequent_elements([1], 1), [1])
        self.assertEqual(top_k_frequent_elements([7, 7, 7, 7], 1), [7])
        self.assertEqual(top_k_frequent_elements([7, 7, 7, 7], 3), [7])

    def test_negative_and_zero_values(self) -> None:
        self.assertEqual(
            top_k_frequent_elements([0, 0, -5, -5, -5, 2, -1], 2),
            [-5, 0],
        )

    def test_k_ge_unique_count(self) -> None:
        self.assertCountEqual(
            top_k_frequent_elements([3, 1, 2, 3], 3),
            [3, 1, 2],
        )
        self.assertCountEqual(
            top_k_frequent_elements([3, 1, 2, 3], 10),
            [3, 1, 2],
        )

    def test_equal_frequencies(self) -> None:
        result = top_k_frequent_elements([1, 2, 3, 4], 2)
        self.assertEqual(len(result), 2)
        self.assertTrue(set(result).issubset({1, 2, 3, 4}))


if __name__ == "__main__":
    unittest.main()
