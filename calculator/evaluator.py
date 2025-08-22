"""
Safe arithmetic expression evaluator using Python's AST.
Supports: +, -, *, /, //, %, **, parentheses, unary +/-. Disallows names and function calls.
"""
from __future__ import annotations

import ast
import operator
from typing import Union

Number = Union[int, float]


_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


class InvalidExpressionError(ValueError):
    """Raised when the provided expression is unsafe or unsupported."""


def _evaluate_ast(node: ast.AST) -> Number:
    if isinstance(node, ast.Expression):
        return _evaluate_ast(node.body)

    if isinstance(node, ast.BinOp):
        left_value = _evaluate_ast(node.left)
        right_value = _evaluate_ast(node.right)
        op_type = type(node.op)
        if op_type not in _BIN_OPS:
            raise InvalidExpressionError(f"Unsupported binary operator: {op_type.__name__}")
        # Optional: Put simple guardrails for exponentiation to prevent enormous results
        if op_type is ast.Pow:
            # Disallow extremely large exponents to avoid DoS-y computations
            if isinstance(right_value, (int, float)) and abs(right_value) > 1000:
                raise InvalidExpressionError("Exponent too large")
        return _BIN_OPS[op_type](left_value, right_value)

    if isinstance(node, ast.UnaryOp):
        operand_value = _evaluate_ast(node.operand)
        op_type = type(node.op)
        if op_type not in _UNARY_OPS:
            raise InvalidExpressionError(f"Unsupported unary operator: {op_type.__name__}")
        return _UNARY_OPS[op_type](operand_value)

    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise InvalidExpressionError(f"Unsupported constant type: {type(node.value).__name__}")

    # Explicitly reject any names, function calls, attributes, containers, etc.
    if isinstance(
        node,
        (
            ast.Name,
            ast.Call,
            ast.Attribute,
            ast.Subscript,
            ast.List,
            ast.Tuple,
            ast.Dict,
            ast.Set,
            ast.ListComp,
            ast.DictComp,
            ast.SetComp,
            ast.GeneratorExp,
            ast.Compare,
            ast.BoolOp,
            ast.Lambda,
            ast.IfExp,
        ),
    ):
        raise InvalidExpressionError(f"Unsupported expression component: {type(node).__name__}")

    raise InvalidExpressionError(f"Unsupported AST node: {type(node).__name__}")


def evaluate(expression: str) -> Number:
    """
    Evaluate a math expression safely and return its numeric value.

    Parameters
    ----------
    expression: str
        The arithmetic expression to evaluate.

    Returns
    -------
    Number
        The numeric result (int or float).

    Raises
    ------
    InvalidExpressionError
        If the expression is unsafe or uses unsupported constructs.
    ZeroDivisionError
        If division by zero is attempted.
    """
    if not isinstance(expression, str):
        raise InvalidExpressionError("Expression must be a string")

    try:
        parsed = ast.parse(expression, mode="eval")
    except SyntaxError as exc:
        raise InvalidExpressionError("Invalid syntax") from exc

    return _evaluate_ast(parsed)


__all__ = ["evaluate", "InvalidExpressionError"]