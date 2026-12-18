def add(left: int, right: int) -> int:
    """Return the sum of two integers."""
    return left + right


def subtract(left: int, right: int) -> int:
    """Return the difference of two integers (left minus right)."""
    return left - right


def divide(left: float, right: float) -> float:
    """Return the quotient of two numbers as a float, raising ValueError when dividing by zero."""
    if right == 0:
        raise ValueError("cannot divide by zero")
    return left / right
