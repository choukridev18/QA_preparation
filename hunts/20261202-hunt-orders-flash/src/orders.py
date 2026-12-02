def line_total(quantity: int, unit_price: float) -> float:
    """Return quantity * unit_price."""
    return quantity * unit_price


def shipping_fee(subtotal: float, free_from: float = 50.0, fee: float = 5.0) -> float:
    """Return 0 if subtotal >= free_from, else fee."""
    if subtotal >= free_from:
        return 0.0
    return fee


def validate_quantity(quantity: int) -> None:
    """Raise ValueError if quantity < 1."""
    if quantity < 1:
        raise ValueError(f"Invalid quantity: {quantity}")