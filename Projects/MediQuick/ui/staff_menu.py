"""Staff-facing console menu."""

from MediQuick.models.medicine import DuplicateMedicineError, Medicine
from MediQuick.services.inventory_service import InventoryService
from MediQuick.services.sales_service import SalesService
from MediQuick.ui.input_helpers import (
    get_integer,
    get_non_empty_input,
    get_non_negative_integer,
    get_positive_price,
    get_yes_no,
)


def staff_login(password: str) -> bool:
    """Authenticate a staff member with up to three attempts."""
    for attempt in range(3):
        entered = input("Enter staff password: ")
        if entered == password:
            print("Login successful.")
            return True
        remaining = 2 - attempt
        if remaining > 0:
            print(f"Incorrect password. {remaining} attempt(s) remaining.")
        else:
            print("Maximum attempts reached.")
    return False


def _display_medicines(inventory: InventoryService) -> None:
    if not inventory.medicines:
        print("No medicines available.")
        return
    for category in inventory.CATEGORIES:
        print(f"\n===== {category} =====")
        items = [
            item for item in inventory.medicines
            if item.category == category
        ]
        if not items:
            print("No items in this category.")
            continue
        for medicine in items:
            stock = "Out of stock" if medicine.stock == 0 else str(medicine.stock)
            print(
                f"{medicine.code} | {medicine.name} | "
                f"Rs.{medicine.price:.2f} | Stock: {stock} | "
                f"Prescription: {medicine.rx}"
            )


def _add_medicine(inventory: InventoryService) -> None:
    print("\n===== ADD MEDICINE =====")
    code = get_non_empty_input("Item code: ")
    if inventory.find(code):
        print("Item code already exists.")
        return
    name = get_non_empty_input("Medicine name: ")
    print("\nCategories:")
    for index, category in enumerate(inventory.CATEGORIES, start=1):
        print(f"{index}. {category}")
    while True:
        choice = get_integer("Choose category (1-4): ")
        if 1 <= choice <= len(inventory.CATEGORIES):
            category = inventory.CATEGORIES[choice - 1]
            break
        print("Invalid category.")
    medicine = Medicine(
        code,
        name,
        category,
        get_positive_price("Price: Rs."),
        get_non_negative_integer("Stock: "),
        get_yes_no("Prescription required? (y/n): ").upper(),
    )
    try:
        inventory.add(medicine)
        print("Medicine added successfully.")
    except DuplicateMedicineError as error:
        print(error)


def _update_medicine(inventory: InventoryService) -> None:
    print("\n===== UPDATE MEDICINE =====")
    medicine = inventory.find(get_non_empty_input("Enter item code: "))
    if medicine is None:
        print("Medicine not found.")
        return
    print(f"\nMedicine: {medicine.name}")
    print("1. Update price")
    print("2. Update stock")
    print("3. Update both")
    print("4. Back")
    choice = get_integer("Enter choice: ")
    if choice == 1:
        medicine.price = get_positive_price("New price: Rs.")
    elif choice == 2:
        medicine.stock = get_non_negative_integer("New stock: ")
    elif choice == 3:
        medicine.price = get_positive_price("New price: Rs.")
        medicine.stock = get_non_negative_integer("New stock: ")
    elif choice == 4:
        return
    else:
        print("Invalid choice.")
        return
    inventory.update(medicine)
    print("Medicine updated successfully.")


def _remove_medicine(inventory: InventoryService) -> None:
    print("\n===== REMOVE MEDICINE =====")
    code = get_non_empty_input("Enter item code: ")
    medicine = inventory.find(code)
    if medicine is None:
        print("Medicine not found.")
        return
    print(f"Selected: {medicine.name}")
    if get_yes_no("Are you sure you want to remove it? (y/n): ") == "y":
        inventory.remove(code)
        print("Medicine removed successfully.")
    else:
        print("Removal cancelled.")


def staff_menu(inventory: InventoryService, sales: SalesService) -> None:
    """Run the staff menu."""
    while True:
        print("\n===== STAFF MENU =====")
        print("1. Add medicine")
        print("2. Update medicine")
        print("3. Remove medicine")
        print("4. View medicine list")
        print("5. Low-stock report")
        print("6. Sales summary")
        print("7. Back")
        choice = get_integer("Enter choice: ")
        if choice == 1:
            _add_medicine(inventory)
        elif choice == 2:
            _update_medicine(inventory)
        elif choice == 3:
            _remove_medicine(inventory)
        elif choice == 4:
            _display_medicines(inventory)
        elif choice == 5:
            low_stock = inventory.low_stock()
            if not low_stock:
                print("No low-stock medicines.")
            else:
                print("\n===== LOW STOCK =====")
                for medicine in low_stock:
                    stock = "Out of stock" if medicine.stock == 0 else str(medicine.stock)
                    print(f"{medicine.code} | {medicine.name} | Stock: {stock}")
        elif choice == 6:
            summary = sales.sales_summary()
            if summary["order_count"] == 0:
                print("No sales recorded yet.")
            else:
                print("\n===== SALES SUMMARY =====")
                print(f"Number of orders: {summary['order_count']}")
                print(f"Total sales: Rs.{summary['total_sales']:.2f}")
                print("\n===== TOP 3 BEST-SELLING ITEMS =====")
                for rank, (name, quantity) in enumerate(summary["top_items"], start=1):
                    print(f"{rank}. {name} - {quantity} units sold")
        elif choice == 7:
            break
        else:
            print("Invalid choice. Please choose from 1 to 7.")
