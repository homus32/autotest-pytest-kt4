import pytest
from calculator import (
    calculate_simple_interest,
    calculate_compound_interest,
    calculate_tax,
)


class TestSimpleInterest:
    def test_calculation(self):
        assert calculate_simple_interest(1000, 5, 2) == 100.0
        assert calculate_simple_interest(500, 10, 1) == 50.0

    def test_zero_values(self):
        assert calculate_simple_interest(0, 5, 2) == 0.0
        assert calculate_simple_interest(1000, 0, 2) == 0.0
        assert calculate_simple_interest(1000, 5, 0) == 0.0

    def test_negative_values(self):
        with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
            calculate_simple_interest(-100, 5, 2)
        with pytest.raises(ValueError):
            calculate_simple_interest(100, -5, 2)
        with pytest.raises(ValueError):
            calculate_simple_interest(100, 5, -2)


class TestCompoundInterest:
    def test_calculation(self):
        result = calculate_compound_interest(1000, 10, 2, 1)
        assert round(result, 2) == 1210.0
        result = calculate_compound_interest(1000, 10, 2, 4)
        assert round(result, 2) == 1218.40

    def test_default_n(self):
        result = calculate_compound_interest(1000, 10, 2)
        assert round(result, 2) == 1210.0

    def test_zero_values(self):
        assert calculate_compound_interest(0, 5, 2) == 0.0
        assert calculate_compound_interest(1000, 0, 2) == 1000.0

    def test_negative_values(self):
        with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
            calculate_compound_interest(-100, 5, 2)

    def test_invalid_n(self):
        with pytest.raises(ValueError, match="должно быть целым положительным числом"):
            calculate_compound_interest(1000, 10, 2, n=-1)
        with pytest.raises(ValueError):
            calculate_compound_interest(1000, 10, 2, n=0)
        with pytest.raises(ValueError):
            calculate_compound_interest(1000, 10, 2, n=1.5)


class TestTax:
    def test_calculation(self):
        assert calculate_tax(1000, 13) == 130.0
        assert calculate_tax(50000, 20) == 10000.0

    def test_zero_values(self):
        assert calculate_tax(0, 13) == 0.0
        assert calculate_tax(1000, 0) == 0.0

    def test_full_tax(self):
        assert calculate_tax(1000, 100) == 1000.0

    def test_invalid_tax_rate(self):
        with pytest.raises(ValueError, match="tax_rate должен быть в диапазоне от 0 до 100"):
            calculate_tax(1000, -1)
        with pytest.raises(ValueError):
            calculate_tax(1000, 101)

    def test_negative_amount(self):
        with pytest.raises(ValueError, match="amount должен быть неотрицательным"):
            calculate_tax(-100, 13)
