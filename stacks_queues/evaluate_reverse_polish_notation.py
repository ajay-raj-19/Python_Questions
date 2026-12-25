"""Evaluate Reverse Polish Notation.

Problem Statement:
    Given an array of strings `tokens` representing an arithmetic expression in
    Reverse Polish Notation (postfix), evaluate and return its integer result.
    Integer division truncates toward zero.

Complexity:
    Time: O(n) where n is len(tokens).
    Space: O(n) in the worst case for the operand stack.
"""

from __future__ import annotations

import unittest


def eval_rpn(tokens: list[str]) -> int:
    """Evaluate a postfix expression `tokens` with truncation toward zero."""
    if not tokens:
        raise ValueError("tokens must not be empty")

    stack: list[int] = []
    operators = {"+", "-", "*", "/"}

    for token in tokens:
        if token not in operators:
            stack.append(int(token))
            continue

        if len(stack) < 2:
            raise ValueError(f"insufficient operands for operator {token!r}")

        right = stack.pop()
        left = stack.pop()
        if token == "+":
            stack.append(left + right)
        elif token == "-":
            stack.append(left - right)
        elif token == "*":
            stack.append(left * right)
        else:
            if right == 0:
                raise ZeroDivisionError("division by zero in RPN expression")
            stack.append(int(left / right))

    if len(stack) != 1:
        raise ValueError("invalid RPN expression")
    return stack[0]


class TestEvalRPN(unittest.TestCase):
    def test_standard_cases(self) -> None:
        self.assertEqual(eval_rpn(["2", "1", "+", "3", "*"]), 9)
        self.assertEqual(eval_rpn(["4", "13", "5", "/", "+"]), 6)
        self.assertEqual(
            eval_rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]),
            22,
        )

    def test_negative_division_truncates_toward_zero(self) -> None:
        self.assertEqual(eval_rpn(["6", "-132", "/"]), 0)
        self.assertEqual(eval_rpn(["-7", "2", "/"]), -3)
        self.assertEqual(eval_rpn(["42"]), 42)

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            eval_rpn([])
        with self.assertRaises(ValueError):
            eval_rpn(["1", "+"])
        with self.assertRaises(ZeroDivisionError):
            eval_rpn(["5", "0", "/"])


if __name__ == "__main__":
    unittest.main()
