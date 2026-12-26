"""Time Based Key-Value Store.

Problem Statement:
    Design a time-based key-value data structure that stores multiple values
    for the same key at different increasing timestamps and retrieves the
    key's value at a given `timestamp` (the largest `t <= timestamp`, or `""`
    if none exists).

Complexity:
    Time: O(1) for `set` (timestamps strictly/monotonically increasing),
          O(log n) for `get` via binary search over timestamps for the key.
    Space: O(M) where M is the total number of `(timestamp, value)` entries.
"""

from __future__ import annotations

from bisect import bisect_right
from collections import defaultdict
import unittest


class TimeMap:
    """Key-value store supporting point-in-time historical queries."""

    def __init__(self) -> None:
        self._store: dict[str, list[tuple[int, str]]] = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        """Store `value` for `key` at `timestamp` (monotonically non-decreasing)."""
        entries = self._store[key]
        if entries and timestamp < entries[-1][0]:
            raise ValueError("timestamps for a key must be non-decreasing")
        entries.append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        """Return value for `key` at greatest stored time <= `timestamp`, or ''."""
        entries = self._store.get(key)
        if not entries:
            return ""
        idx = bisect_right(entries, (timestamp, "\U0010ffff")) - 1
        return entries[idx][1] if idx >= 0 else ""


class TestTimeMap(unittest.TestCase):
    def test_standard_operations(self) -> None:
        tm = TimeMap()
        tm.set("foo", "bar", 1)
        self.assertEqual(tm.get("foo", 1), "bar")
        self.assertEqual(tm.get("foo", 3), "bar")
        self.assertEqual(tm.get("foo", 0), "")

        tm.set("foo", "bar2", 4)
        self.assertEqual(tm.get("foo", 4), "bar2")
        self.assertEqual(tm.get("foo", 5), "bar2")
        self.assertEqual(tm.get("foo", 2), "bar")

    def test_missing_key_and_multiple_keys(self) -> None:
        tm = TimeMap()
        self.assertEqual(tm.get("missing", 10), "")
        tm.set("love", "high", 10)
        tm.set("love", "low", 20)
        self.assertEqual(tm.get("love", 5), "")
        self.assertEqual(tm.get("love", 10), "high")
        self.assertEqual(tm.get("love", 15), "high")
        self.assertEqual(tm.get("love", 25), "low")


if __name__ == "__main__":
    unittest.main()
