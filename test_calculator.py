import pytest
from calculator import add, subtract, multiply, divide, modulo, power, sqrt, factorial


class TestAdd:
    def test_positive(self):
        assert add(2, 3) == 5

    def test_negative(self):
        assert add(-1, -2) == -3

    def test_zero(self):
        assert add(0, 0) == 0

    def test_float(self):
        assert add(1.5, 2.5) == 4.0


class TestSubtract:
    def test_basic(self):
        assert subtract(5, 3) == 2

    def test_negative_result(self):
        assert subtract(3, 5) == -2

    def test_zero(self):
        assert subtract(0, 0) == 0


class TestMultiply:
    def test_positive(self):
        assert multiply(3, 4) == 12

    def test_by_zero(self):
        assert multiply(5, 0) == 0

    def test_negative(self):
        assert multiply(-2, 3) == -6


class TestDivide:
    def test_basic(self):
        assert divide(10, 2) == 5.0

    def test_float_result(self):
        assert divide(1, 3) == pytest.approx(0.3333, rel=1e-3)

    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(5, 0)


class TestModulo:
    def test_basic(self):
        assert modulo(10, 3) == 1

    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            modulo(5, 0)

    def test_negative_a(self):
        assert modulo(-7, 3) == 2

    def test_float(self):
        assert modulo(7.3, 2.5) == pytest.approx(2.3)


class TestPower:
    def test_basic(self):
        assert power(2, 3) == 8

    def test_zero_exponent(self):
        assert power(5, 0) == 1

    def test_negative_exponent(self):
        assert power(2, -1) == 0.5

    def test_zero_base_negative_exponent(self):
        with pytest.raises(ValueError):
            power(0, -1)


class TestSqrt:
    def test_perfect_square(self):
        assert sqrt(9) == 3.0

    def test_zero(self):
        assert sqrt(0) == 0.0

    def test_float(self):
        assert sqrt(2) == pytest.approx(1.4142, rel=1e-3)

    def test_negative(self):
        with pytest.raises(ValueError, match="negative"):
            sqrt(-1)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_basic(self):
        assert factorial(5) == 120

    def test_large(self):
        assert factorial(10) == 3628800

    def test_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_float(self):
        with pytest.raises(ValueError):
            factorial(3.5)

    def test_bool(self):
        with pytest.raises(ValueError):
            factorial(True)
        with pytest.raises(ValueError):
            factorial(False)
