"""Billing calculations."""

from typing import Dict, Iterable

from MediQuick.models.cart import Cart
from MediQuick.models.medicine import Medicine


class BillingService:
    """Calculates cart totals using the application's pricing rules."""

    GST_RATE = 0.12

    def subtotal(self, cart: Cart, medicines: Iterable[Medicine]) -> float:
        """Calculate the cart subtotal."""
        lookup = {medicine.code: medicine for medicine in medicines}
        return sum(
            lookup[code].price * quantity
            for code, quantity in cart.items.items()
            if code in lookup
        )

    def calculate(self, cart: Cart, medicines: Iterable[Medicine]) -> Dict[str, float]:
        """Calculate subtotal, GST, and grand total."""
        subtotal = self.subtotal(cart, medicines)
        gst = subtotal * self.GST_RATE
        return {
            "subtotal": subtotal,
            "gst": gst,
            "total": subtotal + gst,
        }

