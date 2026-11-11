import pytest

from calc import add, div


def test_add():
    assert add(2, 3) == 5


def test_div():
    assert div(6, 3) == 2
    assert div(7, 2) == 3.5


def test_div_by_zero():
    with pytest.raises(ValueError, match="division by zero"):
        div(1, 0)
