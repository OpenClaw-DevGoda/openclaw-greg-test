"""Simple utility functions for the openclaw-greg-test repository.

Provides basic arithmetic and a greeting function used in example tests.
"""

def add(a: int, b: int) -> int:
    """Return the sum of a and b."""
    return a + b


def subtract(a: int, b: int) -> int:
    """Return the difference of a and b (a - b)."""
    return a - b


def greet(name: str) -> str:
    """Return a friendly greeting for the given name."""
    return f"Hello, {name}!"
