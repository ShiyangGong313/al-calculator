import pytest
from calculator import add, subtract, multiply, divide, solve_suvat


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(10, 4) == 6


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide():
    assert divide(10, 4) == 2.5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)

def test_suvat_known_u_a_t():
    result, _ = solve_suvat(0, None, 2, None, 5)
    assert result["v"] == 10
    assert result["s"] == 25


def test_suvat_known_u_v_s():
    result, _ = solve_suvat(10, 20, None, 150, None)
    assert result["t"] == 10
    assert result["a"] == 1
