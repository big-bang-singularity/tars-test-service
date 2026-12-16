from tars_live_test import add
from tars_live_test.calculator import subtract


def test_add() -> None:
    assert add(2, 3) == 5


def test_subtract_positive_result() -> None:
    assert subtract(5, 3) == 2


def test_subtract_negative_result() -> None:
    assert subtract(3, 5) == -2


def test_subtract_zero_result() -> None:
    assert subtract(4, 4) == 0
