"""Medicine domain model and domain exceptions."""

from dataclasses import dataclass


class MediQuickError(Exception):
    """Base exception for MediQuick application errors."""


class InsufficientStockError(MediQuickError):
    """Raised when a requested quantity exceeds available stock."""


class DuplicateMedicineError(MediQuickError):
    """Raised when a medicine code is already registered."""


@dataclass
class Medicine:
    """A medicine available in the pharmacy inventory."""

    code: str
    name: str
    category: str
    price: float
    stock: int
    rx: str

    def __post_init__(self) -> None:
        self.code = self.code.strip()
        self.name = self.name.strip()
        self.category = self.category.strip()
        self.rx = self.rx.strip().upper()

    def is_available(self, quantity: int) -> bool:
        """Return whether the requested quantity can be supplied."""
        return quantity > 0 and self.stock >= quantity

    def reduce_stock(self, quantity: int) -> None:
        """Reduce stock or raise if the quantity cannot be supplied."""
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if quantity > self.stock:
            raise InsufficientStockError(
                f"Only {self.stock} units of {self.name} are available."
            )
        self.stock -= quantity

