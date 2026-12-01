"""Shopping cart domain model."""

from collections import OrderedDict
from typing import Dict

from MediQuick.models.medicine import InsufficientStockError, Medicine


class Cart:
    """Stores medicine codes and quantities selected by a customer."""

    def __init__(self) -> None:
        self.items: Dict[str, int] = OrderedDict()

    def add(self, medicine: Medicine, quantity: int) -> None:
        """Add a medicine or increase its existing cart quantity."""
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        current = self.items.get(medicine.code, 0)
        if current + quantity > medicine.stock:
            raise InsufficientStockError(
                f"Only {medicine.stock} units are available. "
                f"You already have {current} in your cart."
            )
        self.items[medicine.code] = current + quantity

    def update(self, medicine: Medicine, quantity: int) -> None:
        """Set the quantity for a medicine already in the cart."""
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if quantity > medicine.stock:
            raise InsufficientStockError(
                f"Only {medicine.stock} units are available."
            )
        self.items[medicine.code] = quantity

    def remove(self, code: str) -> None:
        """Remove an item by its medicine code."""
        self.items.pop(code, None)

    def is_empty(self) -> bool:
        """Return whether the cart contains no items."""
        return not self.items

    def clear(self) -> None:
        """Remove all cart items."""
        self.items.clear()

