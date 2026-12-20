"""Word Search II (Trie + Backtracking).

Problem Statement:
    Given an m x n board of characters and a list of words, return all words
    that can be constructed from sequentially adjacent cells (horizontally or
    vertically). The same cell may not be used more than once in a word.
    All words are stored in a Trie so DFS searches all targets simultaneously
    and prunes exhausted branches.

Complexity:
    Time: O(M * N * 3^(L - 1) + W * L), where M x N is the board size, W is the
          number of words, and L is the maximum word length (first step has 4
          directions, subsequent steps at most 3).
    Space: O(W * L) for the Trie plus O(L) recursion stack.
"""

from __future__ import annotations

import unittest


class _TrieNode:
    __slots__ = ("children", "word")

    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.word: str | None = None


def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    """Return all unique words from `words` found on `board`."""
    if not board or not board[0] or not words:
        return []

    root = _TrieNode()
    for word in words:
        if not word:
            continue
        node = root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = _TrieNode()
            node = node.children[ch]
        node.word = word

    rows, cols = len(board), len(board[0])
    # Work on a shallow copy of rows so the caller's board is not mutated.
    grid = [row[:] for row in board]
    found: list[str] = []

    def dfs(r: int, c: int, parent: _TrieNode) -> None:
        ch = grid[r][c]
        node = parent.children.get(ch)
        if node is None:
            return

        if node.word is not None:
            found.append(node.word)
            node.word = None  # Avoid duplicates.

        grid[r][c] = "#"
        if r > 0 and grid[r - 1][c] in node.children:
            dfs(r - 1, c, node)
        if r + 1 < rows and grid[r + 1][c] in node.children:
            dfs(r + 1, c, node)
        if c > 0 and grid[r][c - 1] in node.children:
            dfs(r, c - 1, node)
        if c + 1 < cols and grid[r][c + 1] in node.children:
            dfs(r, c + 1, node)
        grid[r][c] = ch

        # Prune leaf nodes from the Trie to speed up future searches.
        if not node.children and node.word is None:
            del parent.children[ch]

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] in root.children:
                dfs(r, c, root)

    return found


class TestWordSearchII(unittest.TestCase):
    def test_standard_board(self) -> None:
        board = [
            ["o", "a", "a", "n"],
            ["e", "t", "a", "e"],
            ["i", "h", "k", "r"],
            ["i", "f", "l", "v"],
        ]
        words = ["oath", "pea", "eat", "rain"]
        self.assertEqual(sorted(find_words(board, words)), ["eat", "oath"])

    def test_duplicate_words_and_prefix_overlap(self) -> None:
        board = [["a", "b"], ["c", "d"]]
        words = ["ab", "ab", "abdc", "abc", "a"]
        self.assertEqual(sorted(find_words(board, words)), ["a", "ab", "abdc"])

    def test_cannot_reuse_same_cell(self) -> None:
        board = [["a", "b"], ["c", "d"]]
        self.assertEqual(find_words(board, ["abcb", "aa"]), [])

    def test_empty_and_single_cell(self) -> None:
        self.assertEqual(find_words([], ["a"]), [])
        self.assertEqual(find_words([[]], ["a"]), [])
        self.assertEqual(find_words([["a"]], []), [])
        self.assertEqual(find_words([["a"]], ["a", "b", ""]), ["a"])

    def test_does_not_mutate_board(self) -> None:
        board = [["a", "b"], ["c", "d"]]
        snapshot = [row[:] for row in board]
        find_words(board, ["ab", "acdb"])
        self.assertEqual(board, snapshot)


if __name__ == "__main__":
    unittest.main()
