def apply_discount(price: float, discount_rate: float) -> float:
    if not 0 <= discount_rate <= 1:
        raise ValueError(f"discount_rate must be between 0 and 1, got {discount_rate}")
    return price * (1 - discount_rate)


def calculate_tva(price: float, tva_rate: float = 0.20) -> float:
    return price * (1 + tva_rate)


def final_price(price: float, discount_rate: float, tva_rate: float = 0.20) -> float:
    discounted = apply_discount(price, discount_rate)
    return calculate_tva(discounted, tva_rate)


def validate_discount(discount_rate: float) -> None:
    if not 0 <= discount_rate <= 1:
        raise ValueError(f"Invalid discount rate: {discount_rate}")