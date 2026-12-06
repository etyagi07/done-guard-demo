"""Price discounts for the demo shop."""

from decimal import ROUND_HALF_UP, Decimal


def apply_discount(price: float, percent: float) -> float:
    """Return the price after a percentage discount, in currency units (2 decimals).

    Raises ValueError if the price is negative or the percentage is outside 0-100.
    """
    if price < 0:
        raise ValueError("price must not be negative")
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")

    discounted = price * (100 - percent) / 100
    return int(discounted * 100) / 100
