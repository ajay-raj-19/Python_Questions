"""LRU Cache (Doubly Linked List + Hash Map).

Problem Statement:
    Design a Least Recently Used (LRU) cache with fixed positive `capacity`
    supporting two operations in O(1) average time:
      - `get(key)`: Return the value if `key` exists in the cache, otherwise -1.
        Mark the key as most recently used.
      - `put(key, value)`: Insert or update `key` with `value` and mark it as
        most recently used. If inserting causes the cache to exceed `capacity`,
        evict the least recently used key.

Complexity:
    Time: O(1) for both `get` and `put`.
    Space: O(capacity) for the hash map and doubly linked list nodes.
"""

from __future__ import annotations

import unittest


class _Node:
    __slots__ = ("key", "val", "prev", "next")

    def __init__(self, key: int = 0, val: int = 0) -> None:
        self.key = key
        self.val = val
        self.prev: _Node | None = None
        self.next: _Node | None = None


class LRUCache:
    """Fixed-capacity LRU cache implemented with a hash map and doubly linked list."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be a positive integer.")
        self.capacity = capacity
        self._cache: dict[int, _Node] = {}
        # Sentinel head (LRU side) and tail (MRU side).
        self._head = _Node()
        self._tail = _Node()
        self._head.next = self._tail
        self._tail.prev = self._head

    def _remove(self, node: _Node) -> None:
        prev_node = node.prev
        next_node = node.next
        assert prev_node is not None and next_node is not None
        prev_node.next = next_node
        next_node.prev = prev_node

    def _append_mru(self, node: _Node) -> None:
        prev_node = self._tail.prev
        assert prev_node is not None
        prev_node.next = node
        node.prev = prev_node
        node.next = self._tail
        self._tail.prev = node

    def get(self, key: int) -> int:
        """Return value for `key` and promote it to MRU, or -1 if absent."""
        node = self._cache.get(key)
        if node is None:
            return -1
        self._remove(node)
        self._append_mru(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        """Insert or update `key`, evicting the LRU entry if over capacity."""
        node = self._cache.get(key)
        if node is not None:
            node.val = value
            self._remove(node)
            self._append_mru(node)
            return

        if len(self._cache) >= self.capacity:
            lru = self._head.next
            assert lru is not None and lru is not self._tail
            self._remove(lru)
            del self._cache[lru.key]

        new_node = _Node(key, value)
        self._cache[key] = new_node
        self._append_mru(new_node)


class TestLRUCache(unittest.TestCase):
    def test_classic_sequence(self) -> None:
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        self.assertEqual(cache.get(1), 1)
        cache.put(3, 3)  # evicts key 2
        self.assertEqual(cache.get(2), -1)
        cache.put(4, 4)  # evicts key 1
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(3), 3)
        self.assertEqual(cache.get(4), 4)

    def test_update_refreshes_recency(self) -> None:
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(1, 15)  # updates value and makes key 1 MRU
        cache.put(3, 30)  # evicts key 2
        self.assertEqual(cache.get(2), -1)
        self.assertEqual(cache.get(1), 15)
        self.assertEqual(cache.get(3), 30)

    def test_single_capacity(self) -> None:
        cache = LRUCache(1)
        self.assertEqual(cache.get(1), -1)
        cache.put(1, 100)
        self.assertEqual(cache.get(1), 100)
        cache.put(2, 200)
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(2), 200)

    def test_negative_keys_and_values(self) -> None:
        cache = LRUCache(2)
        cache.put(-1, -10)
        cache.put(0, 0)
        self.assertEqual(cache.get(-1), -10)
        self.assertEqual(cache.get(0), 0)

    def test_non_positive_capacity_raises(self) -> None:
        with self.assertRaises(ValueError):
            LRUCache(0)
        with self.assertRaises(ValueError):
            LRUCache(-3)


if __name__ == "__main__":
    unittest.main()
