"""Order domain models."""

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class OrderLine:
    """One medicine line in an order."""

    code: str
    name: str
    quantity: int
    unit_price: float

    @property
    def line_total(self) -> float:
        """Return the total for this order line."""
        return self.quantity * self.unit_price


@dataclass
class Order:
    """A complete customer order."""

    order_no: int
    lines: Iterable[OrderLine]

