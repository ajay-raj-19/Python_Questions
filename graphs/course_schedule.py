"""Course Schedule (Topological Sort / Kahn's Algorithm).

Problem Statement:
    There are `num_courses` courses labeled from `0` to `num_courses - 1`.
    You are given a list `prerequisites` where each pair `[course, prereq]`
    indicates that you must take `prereq` before taking `course`.
    Determine whether it is possible to finish all courses.

Complexity:
    Time: O(V + E) where V is `num_courses` and E is `len(prerequisites)`.
    Space: O(V + E) for the adjacency list, in-degree array, and queue.
"""

from __future__ import annotations

from collections import deque
import unittest


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    """Return True if all courses can be completed without cyclic dependencies."""
    if num_courses < 0:
        raise ValueError("num_courses must be non-negative")
    if num_courses == 0:
        return True

    graph: list[list[int]] = [[] for _ in range(num_courses)]
    in_degree: list[int] = [0] * num_courses

    for course, prereq in prerequisites:
        if not (0 <= course < num_courses and 0 <= prereq < num_courses):
            raise ValueError(f"Invalid course index in pair [{course}, {prereq}]")
        graph[prereq].append(course)
        in_degree[course] += 1

    queue: deque[int] = deque(i for i in range(num_courses) if in_degree[i] == 0)
    completed = 0

    while queue:
        node = queue.popleft()
        completed += 1
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return completed == num_courses


class TestCanFinish(unittest.TestCase):
    def test_acyclic_schedules(self) -> None:
        self.assertTrue(can_finish(2, [[1, 0]]))
        self.assertTrue(can_finish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))

    def test_cyclic_schedules(self) -> None:
        self.assertFalse(can_finish(2, [[1, 0], [0, 1]]))
        self.assertFalse(can_finish(3, [[0, 1], [1, 2], [2, 0]]))
        self.assertFalse(can_finish(1, [[0, 0]]))

    def test_empty_and_single_course(self) -> None:
        self.assertTrue(can_finish(0, []))
        self.assertTrue(can_finish(1, []))
        self.assertTrue(can_finish(5, []))

    def test_duplicate_edges(self) -> None:
        self.assertTrue(can_finish(2, [[1, 0], [1, 0]]))
        self.assertFalse(can_finish(2, [[1, 0], [0, 1], [1, 0]]))

    def test_disconnected_with_cycle_in_one_component(self) -> None:
        self.assertFalse(can_finish(5, [[1, 0], [3, 2], [2, 4], [4, 3]]))

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            can_finish(-1, [])
        with self.assertRaises(ValueError):
            can_finish(2, [[2, 0]])


if __name__ == "__main__":
    unittest.main()
