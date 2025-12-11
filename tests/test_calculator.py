import pytest
from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax

# --- Тесты для calculate_simple_interest ---

def test_simple_interest_correct_calculation():
    assert calculate_simple_interest(1000, 5, 1) == 50.0
    assert calculate_simple_interest(2000, 2.5, 2) == 100.0
    assert calculate_simple_interest(500, 10, 0.5) == 25.0

def test_simple_interest_zero_values():
    assert calculate_simple_interest(0, 5, 1) == 0.0
    assert calculate_simple_interest(1000, 0, 1) == 0.0
    assert calculate_simple_interest(1000, 5, 0) == 0.0
    assert calculate_simple_interest(0, 0, 0) == 0.0

def test_simple_interest_negative_values():
    with pytest.raises(ValueError, match="Аргументы principal, rate, time должны быть неотрицательными"):
        calculate_simple_interest(-1000, 5, 1)
    with pytest.raises(ValueError, match="Аргументы principal, rate, time должны быть неотрицательными"):
        calculate_simple_interest(1000, -5, 1)
    with pytest.raises(ValueError, match="Аргументы principal, rate, time должны быть неотрицательными"):
        calculate_simple_interest(1000, 5, -1)
    with pytest.raises(ValueError, match="Аргументы principal, rate, time должны быть неотрицательными"):
        calculate_simple_interest(-1000, -5, -1)

# --- Тесты для calculate_compound_interest ---

def test_compound_interest_correct_calculation():
    assert calculate_compound_interest(1000, 5, 1) == pytest.approx(1050.0)
    assert calculate_compound_interest(1000, 5, 1, n=2) == pytest.approx(1050.625)
    assert calculate_compound_interest(5000, 3.5, 5, n=4) == pytest.approx(5947.491295, rel=1e-6)

def test_compound_interest_zero_values():
    assert calculate_compound_interest(0, 5, 1) == 0.0
    assert calculate_compound_interest(1000, 0, 1) == 1000.0
    assert calculate_compound_interest(1000, 5, 0) == 1000.0
    assert calculate_compound_interest(0, 0, 0) == 0.0

def test_compound_interest_negative_values():
    with pytest.raises(ValueError, match="Аргументы principal, rate, time должны быть неотрицательными"):
        calculate_compound_interest(-1000, 5, 1)
    with pytest.raises(ValueError, match="Аргументы principal, rate, time должны быть неотрицательными"):
        calculate_compound_interest(1000, -5, 1)
    with pytest.raises(ValueError, match="Аргументы principal, rate, time должны быть неотрицательными"):
        calculate_compound_interest(1000, 5, -1)
    with pytest.raises(ValueError, match="Аргументы principal, rate, time должны быть неотрицательными"):
        calculate_compound_interest(-1000, -5, -1)

def test_compound_interest_invalid_n():
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 1, n=0)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 1, n=-1)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 1, n=1.5)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 1, n="text")

# --- Тесты для calculate_tax ---

def test_calculate_tax_correct_calculation():
    assert calculate_tax(100, 10) == 10.0
    assert calculate_tax(250, 20) == 50.0
    assert calculate_tax(1000, 7.5) == 75.0

def test_calculate_tax_zero_amount():
    assert calculate_tax(0, 10) == 0.0

def test_calculate_tax_invalid_tax_rate():
    with pytest.raises(ValueError):
        calculate_tax(100, 0)
    with pytest.raises(ValueError):
        calculate_tax(100, 100)
    with pytest.raises(ValueError):
        calculate_tax(100, -5)
    with pytest.raises(ValueError):
        calculate_tax(100, 105)

def test_calculate_tax_negative_amount():
    with pytest.raises(ValueError):
        calculate_tax(-100, 10)