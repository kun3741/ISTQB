import pytest
from app.calculator import Calculator


@pytest.fixture()
def calculator():
    return Calculator()

def test_addition(calculator):
    assert calculator.add(2, 3) == 5


def test_subtraction(calculator):
    assert calculator.subtract(10, 4) == 6


def test_multiplication(calculator):
    assert calculator.multiply(3, 7) == 21


def test_division(calculator):
    assert calculator.divide(10, 2) == 5


def test_divide_by_zero(calculator):
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculator.divide(10, 0)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (5, 6, 11),
        (0.5, 0.5, 1.0),
        (-3, 3, 0),
        (0, 0, 0),
        (-5, -10, -15),
    ]
)
def test_addition_multiple(calculator, a, b, expected):
    assert calculator.add(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 3, 7),
        (0, 5, -5),
        (-3, -3, 0),
        (100, 50, 50),
    ]
)
def test_subtraction_multiple(calculator, a, b, expected):
    assert calculator.subtract(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 6),
        (0, 100, 0),
        (-2, 5, -10),
        (-3, -4, 12),
        (0.5, 4, 2.0),
    ]
)
def test_multiplication_multiple(calculator, a, b, expected):
    assert calculator.multiply(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5),
        (7, 2, 3.5),
        (-9, 3, -3),
        (0, 5, 0),
        (1, 3, 1 / 3),
    ]
)
def test_division_multiple(calculator, a, b, expected):
    assert calculator.divide(a, b) == pytest.approx(expected)
