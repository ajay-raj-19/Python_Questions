"""Task Scheduler.

Problem Statement:
    Given a list of CPU `tasks` represented by uppercase letters and a non-negative
    cooling interval `n` between identical tasks, return the minimum number of
    intervals the CPU needs to finish all tasks (idle slots may be inserted).

Complexity:
    Time: O(T + K log K) where T is len(tasks) and K is the number of unique
          tasks (at most 26), or O(T) bounded by alphabet size.
    Space: O(K) for the frequency counter and max-heap.
"""

from __future__ import annotations

import heapq
import unittest
from collections import Counter, deque


def least_interval(tasks: list[str], n: int) -> int:
    """Return the minimum CPU intervals required to execute all `tasks`."""
    if not tasks:
        return 0
    if n <= 0:
        return len(tasks)

    counts = Counter(tasks)
    max_heap = [-count for count in counts.values()]
    heapq.heapify(max_heap)

    cooldown: deque[tuple[int, int]] = deque()
    time = 0

    while max_heap or cooldown:
        time += 1
        if max_heap:
            remaining = heapq.heappop(max_heap) + 1
            if remaining < 0:
                cooldown.append((remaining, time + n))
        elif cooldown:
            time = cooldown[0][1]

        while cooldown and cooldown[0][1] <= time:
            remaining, _ = cooldown.popleft()
            heapq.heappush(max_heap, remaining)

    return time


class TestTaskScheduler(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(least_interval(["A", "A", "A", "B", "B", "B"], 2), 8)
        self.assertEqual(least_interval(["A", "C", "A", "B", "D", "B"], 1), 6)
        self.assertEqual(least_interval(["A", "A", "A", "B", "B", "B"], 3), 10)

    def test_zero_cooldown_and_single_task(self) -> None:
        self.assertEqual(least_interval(["A", "A", "A", "B", "B", "B"], 0), 6)
        self.assertEqual(least_interval(["A"], 5), 1)
        self.assertEqual(least_interval([], 2), 0)

    def test_many_unique_tasks_no_idle(self) -> None:
        self.assertEqual(least_interval(["A", "A", "B", "C", "D", "E"], 2), 6)


if __name__ == "__main__":
    unittest.main()
