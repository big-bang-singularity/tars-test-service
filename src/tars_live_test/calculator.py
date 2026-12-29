import math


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


def clamp(value: float, low: float, high: float) -> float:
    """Return value limited to the range low..high, raising TypeError for non-numbers, ValueError for NaN and ValueError when low is greater than high."""
    if not all(isinstance(item, (int, float)) for item in (value, low, high)):
        raise TypeError("clamp needs numbers")
    if any(isinstance(item, float) and math.isnan(item) for item in (value, low, high)):
        raise ValueError("clamp is undefined for NaN")
    if low > high:
        raise ValueError("clamp needs low <= high")
    return min(max(value, low), high)


def sign(value: float) -> int:
    """Return -1, 0 or 1 for a negative, zero or positive int or float, raising TypeError for any other type and ValueError for NaN."""
    if not isinstance(value, (int, float)):
        raise TypeError("sign needs a number")
    if isinstance(value, float) and math.isnan(value):
        raise ValueError("sign is undefined for NaN")
    if value > 0:
        return 1
    if value < 0:
        return -1
    return 0
