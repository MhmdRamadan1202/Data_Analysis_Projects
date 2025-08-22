# Safe Python Calculator

A simple, safe arithmetic expression calculator implemented in Python using the AST module.

Supports: `+`, `-`, `*`, `/`, `//`, `%`, `**`, parentheses, and unary `+`/`-`.
Blocks names, function calls, attributes, and other non-arithmetic constructs.

## Quick start

```bash
python /workspace/cli.py "2 + 3 * 4"
# 14
```

Interactive mode:

```bash
python /workspace/cli.py
# Safe Calculator - type expressions to evaluate. Type 'exit' or 'quit' to leave.
>> 7 / 2
# 3.5
>> 2 * (3 + 4)
# 14
>> exit
```

## Run tests

```bash
python -m unittest -q
```

## Notes
- Division by zero raises a `ZeroDivisionError`.
- Invalid or unsafe input raises `InvalidExpressionError`.
- Exponentiation with extremely large exponents is blocked to avoid excessive computation.

