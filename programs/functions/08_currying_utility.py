"""
Function Currying Utility.

Currying transforms a function f(a, b, c) into f(a)(b)(c).
"""

from typing import Callable


def curry_2(func: Callable) -> Callable:
    """Curry a 2-argument function."""
    def curried(a):
        return lambda b: func(a, b)
    return curried


def multiply(x: int, y: int) -> int:
    return x * y


if __name__ == "__main__":
    print("=== Currying Utility ===")
    curried_mult = curry_2(multiply)
    double = curried_mult(2)
    triple = curried_mult(3)

    print(f"double(10): {double(10)}")
    print(f"triple(10): {triple(10)}")
