import pytest

from starter_code import calculate_average, divide, is_even


@pytest.mark.parametrize("number, expected", [(2, True), (3, False)])
def test_is_even(number, expected):
    raise AssertionError("TODO: add an assertion for is_even")


def test_calculate_average():
    raise AssertionError("TODO: add an assertion for calculate_average")


def test_calculate_average_with_empty_list():
    raise AssertionError("TODO: add an assertion for an empty list")


@pytest.mark.parametrize("dividend, divisor, expected", [(10, 2, 5), (9, 3, 3)])
def test_divide(dividend, divisor, expected):
    raise AssertionError("TODO: add an assertion for divide")


def test_divide_by_zero():
    raise AssertionError("TODO: use pytest.raises for division by zero")
