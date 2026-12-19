def add(left: int, right: int) -> int:
    """Return the sum of two integers."""
    return left + right


def subtract(left: int, right: int) -> int:
    """Return the difference of two integers (left minus right)."""
    return left - right


def divide(a: float, b: float) -> float:
    """Return the quotient a divided by b as a float, raising ValueError when b is zero."""
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def modulo(a: float, b: float) -> float:
    """Return the remainder of a divided by b, raising ValueError when b is zero."""
    if b == 0:
        raise ValueError("cannot take modulo by zero")
    return a % b


def absolute(value: float) -> float:
    """Return the absolute value of an int or float, raising TypeError for any other type."""
    if not isinstance(value, (int, float)):
        raise TypeError("absolute needs a number")
    return abs(value)
