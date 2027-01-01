"""Asteroid Collision.

Problem Statement:
    Given an array `asteroids` of non-zero integers representing asteroids in a
    row (absolute value is size; sign is direction: positive right, negative
    left), simulate collisions when two asteroids meet (smaller explodes; equal
    sizes both explode) and return the surviving asteroids.

Complexity:
    Time: O(n) where n is len(asteroids) (each asteroid is pushed/popped at most once).
    Space: O(n) for the surviving asteroid stack.
"""

from __future__ import annotations

import unittest


def asteroid_collision(asteroids: list[int]) -> list[int]:
    """Return the surviving asteroids after all collisions."""
    stack: list[int] = []

    for ast in asteroids:
        if ast == 0:
            raise ValueError("asteroid sizes must be non-zero")

        alive = True
        while alive and stack and stack[-1] > 0 and ast < 0:
            top = stack[-1]
            if top < -ast:
                stack.pop()
            elif top == -ast:
                stack.pop()
                alive = False
            else:
                alive = False

        if alive:
            stack.append(ast)

    return stack


class TestAsteroidCollision(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(asteroid_collision([5, 10, -5]), [5, 10])
        self.assertEqual(asteroid_collision([8, -8]), [])
        self.assertEqual(asteroid_collision([10, 2, -5]), [10])

    def test_non_colliding_and_chain_reactions(self) -> None:
        self.assertEqual(asteroid_collision([-2, -1, 1, 2]), [-2, -1, 1, 2])
        self.assertEqual(asteroid_collision([1, 2, 3, -10]), [-10])
        self.assertEqual(asteroid_collision([]), [])

    def test_zero_size_raises(self) -> None:
        with self.assertRaises(ValueError):
            asteroid_collision([5, 0])


if __name__ == "__main__":
    unittest.main()
