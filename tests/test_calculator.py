import pytest

from src.calculator import (
    add,
    calculate_average,
    divide,
    is_even,
    multiply,
    power,
    subtract,
)


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(7, 2) == 5


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide():
    assert divide(8, 2) == 4


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(8, 0)


def test_average():
    assert calculate_average([2, 4, 6]) == 4


def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


def test_power():
    assert power(2, 3) == 8


def test_is_even():
    assert is_even(4)
    assert not is_even(5)
