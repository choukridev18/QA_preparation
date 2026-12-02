import pytest
from src.orders import line_total, shipping_fee, validate_quantity


def test_line_total_integer_price():
    assert line_total(2, 10.0) == 20.0


def test_shipping_below_threshold():
    assert shipping_fee(30.0) == 5.0


def test_line_total_with_decimals():
    result = line_total(3, 9.99)
    assert result == 29.97


def test_validate_quantity_zero():
    with pytest.raises(ValueError):
        validate_quantity(0)


def test_shipping_free_above_threshold():
    assert shipping_fee(60.0) == 0.0
