#!/usr/bin/env python3
"""
CLI for the safe calculator.

Usage:
  python cli.py "2 + 3 * 4"
  python cli.py      # Starts interactive mode
"""
from __future__ import annotations

import argparse
import sys

from calculator.evaluator import evaluate, InvalidExpressionError


def run_once(expression: str) -> int:
    try:
        result = evaluate(expression)
        print(result)
        return 0
    except ZeroDivisionError:
        print("Error: Division by zero", file=sys.stderr)
        return 2
    except InvalidExpressionError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


def run_repl() -> int:
    print("Safe Calculator - type expressions to evaluate. Type 'exit' or 'quit' to leave.")
    while True:
        try:
            line = input(">> ").strip()
        except EOFError:
            print()
            break
        if not line:
            continue
        if line.lower() in {"exit", "quit"}:
            break
        code = run_once(line)
        # Keep REPL alive regardless of errors
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Evaluate arithmetic expressions safely.")
    parser.add_argument("expression", nargs="?", help="Expression to evaluate, e.g., '2 + 3 * 4'")
    args = parser.parse_args(argv)

    if args.expression is not None:
        return run_once(args.expression)
    return run_repl()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))