"""Car Fleet.

Problem Statement:
    There are `n` cars heading toward a destination at `target` miles along a
    one-lane road. Given `position` and `speed` arrays of length `n`, a faster
    car catches up to a slower car ahead and joins its fleet (matching its
    speed). Return the number of distinct car fleets that arrive at `target`.

Complexity:
    Time: O(n log n) due to sorting cars by starting position descending.
    Space: O(n) for the sorted car pairs and arrival time stack.
"""

from __future__ import annotations

import unittest


def car_fleet(target: int, position: list[int], speed: list[int]) -> int:
    """Return the number of car fleets reaching `target`."""
    if len(position) != len(speed):
        raise ValueError("position and speed must have the same length")
    if not position:
        return 0

    cars = sorted(zip(position, speed), reverse=True)
    fleets: list[float] = []

    for pos, spd in cars:
        if spd <= 0:
            raise ValueError("car speed must be positive")
        arrival = (target - pos) / spd
        if not fleets or arrival > fleets[-1]:
            fleets.append(arrival)

    return len(fleets)


class TestCarFleet(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]), 3)
        self.assertEqual(car_fleet(10, [3], [3]), 1)
        self.assertEqual(car_fleet(100, [0, 2, 4], [4, 2, 1]), 1)

    def test_tie_at_target_forms_single_fleet(self) -> None:
        self.assertEqual(car_fleet(10, [6, 8], [3, 2]), 2)
        self.assertEqual(car_fleet(10, [0, 5], [2, 1]), 1)

    def test_empty_and_invalid_inputs(self) -> None:
        self.assertEqual(car_fleet(10, [], []), 0)
        with self.assertRaises(ValueError):
            car_fleet(10, [1, 2], [1])
        with self.assertRaises(ValueError):
            car_fleet(10, [1], [0])


if __name__ == "__main__":
    unittest.main()
