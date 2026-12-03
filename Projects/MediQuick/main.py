"""Application entry point and dependency wiring."""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from MediQuick.repositories.medicine_repository import MedicineRepository
from MediQuick.repositories.order_repository import OrderRepository
from MediQuick.services.billing_service import BillingService
from MediQuick.services.inventory_service import InventoryService
from MediQuick.services.sales_service import SalesService
from MediQuick.ui.customer_menu import customer_menu
from MediQuick.ui.input_helpers import get_integer
from MediQuick.ui.staff_menu import staff_login, staff_menu


def main() -> None:
    """Initialize repositories and services, then start the top-level menu."""
    base_dir = Path(__file__).resolve().parent
    load_dotenv(base_dir / ".env")

    staff_password = os.getenv("STAFF_PASSWORD")
    if not staff_password:
        raise RuntimeError(
            "STAFF_PASSWORD must be set in the environment or project .env file."
        )

    data_dir = Path(os.getenv("MEDIQUICK_DATA_DIR", "data"))
    if not data_dir.is_absolute():
        data_dir = base_dir / data_dir

    medicine_repository = MedicineRepository(data_dir / "medicines.csv")
    order_repository = OrderRepository(data_dir / "orders.csv")

    inventory = InventoryService(medicine_repository)
    billing = BillingService()
    sales = SalesService(inventory, medicine_repository, order_repository)

    while True:
        print("\n===== MediQuick =====")
        print("1. Staff")
        print("2. Customer")
        print("3. Exit")
        choice = get_integer("Enter choice: ")
        if choice == 1:
            if staff_login(staff_password):
                staff_menu(inventory, sales)
        elif choice == 2:
            customer_menu(inventory, billing, sales)
        elif choice == 3:
            print("Thank you for using MediQuick!")
            break
        else:
            print("Invalid choice. Please choose from 1 to 3.")


if __name__ == "__main__":
    main()
