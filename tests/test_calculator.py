import pytest

from tars_live_test import add
from tars_live_test.calculator import absolute, clamp, divide, modulo, sign, subtract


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


def test_absolute_negative_int() -> None:
    assert absolute(-3) == 3


def test_absolute_float() -> None:
    assert absolute(2.5) == 2.5


def test_absolute_negative_float() -> None:
    assert absolute(-2.5) == 2.5


def test_absolute_non_number_raises_type_error() -> None:
    with pytest.raises(TypeError, match="^absolute needs a number$"):
        absolute("x")


def test_sign_negative_int() -> None:
    assert sign(-3) == -1


def test_sign_zero() -> None:
    assert sign(0) == 0


def test_sign_positive_float() -> None:
    assert sign(2.5) == 1


def test_sign_negative_float() -> None:
    assert sign(-0.5) == -1


def test_sign_non_number_raises_type_error() -> None:
    with pytest.raises(TypeError, match="^sign needs a number$"):
        sign("x")


def test_sign_nan_raises_value_error() -> None:
    with pytest.raises(ValueError, match="^sign is undefined for NaN$"):
        sign(float("nan"))


def test_clamp_above_range_returns_high() -> None:
    assert clamp(5, 0, 3) == 3


def test_clamp_below_range_returns_low() -> None:
    assert clamp(-1, 0, 3) == 0


def test_clamp_float_within_range_is_unchanged() -> None:
    assert clamp(2.5, 0, 3) == 2.5


def test_clamp_low_greater_than_high_raises_value_error() -> None:
    with pytest.raises(ValueError, match="^clamp needs low <= high$"):
        clamp(1, 3, 0)


def test_clamp_non_number_raises_type_error() -> None:
    with pytest.raises(TypeError, match="^clamp needs numbers$"):
        clamp("x", 0, 1)


def test_clamp_nan_value_raises_value_error() -> None:
    with pytest.raises(ValueError, match="^clamp is undefined for NaN$"):
        clamp(float("nan"), 0, 3)


def test_clamp_nan_low_raises_value_error() -> None:
    with pytest.raises(ValueError, match="^clamp is undefined for NaN$"):
        clamp(1, float("nan"), 3)


def test_clamp_nan_high_raises_value_error() -> None:
    with pytest.raises(ValueError, match="^clamp is undefined for NaN$"):
        clamp(1, 0, float("nan"))
