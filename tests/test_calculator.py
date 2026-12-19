import pytest

from tars_live_test import add
from tars_live_test.calculator import divide, modulo, subtract


def test_add() -> None:
    assert add(2, 3) == 5


def test_subtract_positive_result() -> None:
    assert subtract(5, 3) == 2


def test_subtract_negative_result() -> None:
    assert subtract(3, 5) == -2


def test_subtract_zero_result() -> None:
    assert subtract(4, 4) == 0


def test_divide_returns_float() -> None:
    result = divide(6, 3)
    assert result == 2.0
    assert isinstance(result, float)


def test_divide_accepts_keyword_arguments() -> None:
    assert divide(a=6, b=3) == 2.0


def test_divide_by_zero_raises_value_error() -> None:
    with pytest.raises(ValueError, match="^cannot divide by zero$"):
        divide(1, 0)


def test_modulo_returns_remainder() -> None:
    assert modulo(7, 3) == 1


def test_modulo_by_zero_raises_value_error() -> None:
    with pytest.raises(ValueError, match="^cannot take modulo by zero$"):
        modulo(1, 0)
