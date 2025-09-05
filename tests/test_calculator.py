from src.calculator import add, subtract, multiply, divide


def test_add_numbers():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract_numbers():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5


def test_multiply_numbers():
    assert multiply(4, 3) == 12
    assert multiply(-2, 3) == -6
    assert multiply(0, 999) == 0