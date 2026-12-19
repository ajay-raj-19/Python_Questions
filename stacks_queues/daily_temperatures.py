"""Daily Temperatures (Monotonic Decreasing Stack).

Problem Statement:
    Given a list of daily temperatures `temperatures`, return a list `answer`
    such that `answer[i]` is the number of days you have to wait after day `i`
    to get a strictly warmer temperature. If no future day is warmer, keep
    `answer[i] == 0`.

Complexity:
    Time: O(n), where n is the number of days (each index is pushed and popped
        at most once).
    Space: O(n) for the monotonic stack and output list.
"""

from __future__ import annotations

import unittest


def daily_temperatures(temperatures: list[int]) -> list[int]:
    """Return days until a strictly warmer temperature for each day."""
    answer = [0] * len(temperatures)
    stack: list[int] = []  # Indices with monotonically non-increasing temperatures.

    for day, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            prev_day = stack.pop()
            answer[prev_day] = day - prev_day
        stack.append(day)

    return answer


class TestDailyTemperatures(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(
            daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]),
            [1, 1, 4, 2, 1, 1, 0, 0],
        )
        self.assertEqual(daily_temperatures([30, 40, 50, 60]), [1, 1, 1, 0])
        self.assertEqual(daily_temperatures([30, 60, 90]), [1, 1, 0])

    def test_empty_and_single_element(self) -> None:
        self.assertEqual(daily_temperatures([]), [])
        self.assertEqual(daily_temperatures([70]), [0])

    def test_monotonic_decreasing_and_duplicates(self) -> None:
        self.assertEqual(daily_temperatures([90, 80, 70, 60]), [0, 0, 0, 0])
        self.assertEqual(daily_temperatures([70, 70, 70, 70]), [0, 0, 0, 0])
        self.assertEqual(daily_temperatures([70, 70, 75, 75, 80]), [2, 1, 2, 1, 0])

    def test_negative_temperatures(self) -> None:
        self.assertEqual(daily_temperatures([-10, -15, -5, 0, -2]), [2, 1, 1, 0, 0])


if __name__ == "__main__":
    unittest.main()
