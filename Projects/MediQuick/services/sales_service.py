"""Order placement and sales reporting business rules."""

from typing import Dict, List

from MediQuick.models.cart import Cart
from MediQuick.models.order import OrderLine
from MediQuick.models.medicine import InsufficientStockError
from MediQuick.repositories.medicine_repository import MedicineRepository
from MediQuick.repositories.order_repository import OrderRepository
from MediQuick.services.inventory_service import InventoryService


class SalesService:
    """Places customer orders and summarizes recorded sales."""

    def __init__(
        self,
        inventory: InventoryService,
        medicine_repository: MedicineRepository,
        order_repository: OrderRepository,
    ) -> None:
        self.inventory = inventory
        self.medicine_repository = medicine_repository
        self.order_repository = order_repository

    def next_order_number(self) -> int:
        """Generate the next order number."""
        order_numbers: List[int] = []
        for row in self.order_repository.load_all():
            try:
                order_numbers.append(int(row["order_no"]))
            except (ValueError, KeyError):
                continue
        return max(order_numbers) + 1 if order_numbers else 2001

    def place_order(self, cart: Cart) -> int:
        """Validate stock, reduce inventory, and record an order."""
        lines: List[OrderLine] = []
        for code, quantity in cart.items.items():
            medicine = self.inventory.find(code)
            if medicine is None:
                raise InsufficientStockError(f"Medicine {code} no longer exists.")
            if quantity > medicine.stock:
                raise InsufficientStockError(
                    f"Insufficient stock for {medicine.name}."
                )
            lines.append(OrderLine(
                code=medicine.code,
                name=medicine.name,
                quantity=quantity,
                unit_price=medicine.price,
            ))

        for line in lines:
            medicine = self.inventory.find(line.code)
            if medicine is not None:
                medicine.reduce_stock(line.quantity)

        order_no = self.next_order_number()
        self.medicine_repository.save_all(self.inventory.medicines)
        self.order_repository.append(order_no, lines)
        cart.clear()
        return order_no

    def sales_summary(self) -> Dict[str, object]:
        """Build sales totals and the three best-selling medicine names."""
        rows = self.order_repository.load_all()
        unique_orders = set()
        total_sales = 0.0
        item_quantities: Dict[str, int] = {}

        for row in rows:
            try:
                unique_orders.add(row["order_no"])
                quantity = int(row["qty"])
                total_sales += float(row["line_total"])
                name = row["name"]
                item_quantities[name] = item_quantities.get(name, 0) + quantity
            except (ValueError, KeyError):
                continue

        sorted_items = sorted(
            item_quantities.items(),
            key=lambda item: item[1],
            reverse=True,
        )
        return {
            "order_count": len(unique_orders),
            "total_sales": total_sales,
            "top_items": sorted_items[:3],
        }
