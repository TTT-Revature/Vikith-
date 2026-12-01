"""Customer-facing console menu."""

from MediQuick.models.cart import Cart
from MediQuick.models.medicine import InsufficientStockError
from MediQuick.services.billing_service import BillingService
from MediQuick.services.inventory_service import InventoryService
from MediQuick.services.sales_service import SalesService
from MediQuick.ui.input_helpers import get_integer, get_non_empty_input, get_yes_no


def _display_medicines(inventory: InventoryService) -> None:
    print("\n===== MEDICINE MENU =====")
    if not inventory.medicines:
        print("No medicines available.")
        return
    for category in inventory.CATEGORIES:
        print(f"\n===== {category} =====")
        for medicine in (
            item for item in inventory.medicines if item.category == category
        ):
            stock = "Out of stock" if medicine.stock == 0 else str(medicine.stock)
            print(
                f"{medicine.code} | {medicine.name} | "
                f"Rs.{medicine.price:.2f} | Stock: {stock} | Rx: {medicine.rx}"
            )


def _view_cart(cart: Cart, inventory: InventoryService, billing: BillingService) -> None:
    print("\n===== YOUR CART =====")
    if cart.is_empty():
        print("Your cart is empty.")
        return
    print(f"{'Name':<30} {'Qty':<5} {'Price':<10} {'Total':<10}")
    for code, quantity in cart.items.items():
        medicine = inventory.find(code)
        if medicine:
            line_total = medicine.price * quantity
            print(
                f"{medicine.name:<30} {quantity:<5} "
                f"{medicine.price:<10.2f} {line_total:<10.2f}"
            )
    totals = billing.calculate(cart, inventory.medicines)
    print("-" * 60)
    print(f"Subtotal: Rs.{totals['subtotal']:.2f}")
    print(f"GST (12%): Rs.{totals['gst']:.2f}")
    print(f"Grand Total: Rs.{totals['total']:.2f}")


def customer_menu(
    inventory: InventoryService,
    billing: BillingService,
    sales: SalesService,
) -> None:
    """Run the customer menu."""
    cart = Cart()
    while True:
        print("\n--- Customer Menu ---")
        print("1. View menu")
        print("2. Search")
        print("3. Add to cart")
        print("4. View cart")
        print("5. Manage cart")
        print("6. Place order")
        print("7. Back")
        choice = get_integer("Enter choice: ")
        if choice == 1:
            _display_medicines(inventory)
        elif choice == 2:
            name = get_non_empty_input("Enter medicine name: ")
            results = inventory.search(name)
            if not results:
                print("No medicines found.")
            else:
                print("\n===== SEARCH RESULTS =====")
                for medicine in results:
                    stock = "Out of stock" if medicine.stock == 0 else str(medicine.stock)
                    print(
                        f"{medicine.code} | {medicine.name} | "
                        f"{medicine.category} | Rs.{medicine.price:.2f} | "
                        f"Stock: {stock} | Rx: {medicine.rx}"
                    )
        elif choice == 3:
            code = get_non_empty_input("Item code: ")
            medicine = inventory.find(code)
            if medicine is None:
                print("Medicine not found.")
            elif medicine.stock == 0:
                print("This medicine is out of stock.")
            else:
                quantity = get_integer("Quantity: ")
                if quantity <= 0:
                    print("Quantity must be greater than zero.")
                elif medicine.rx == "Y":
                    print(f"{medicine.code} is prescription-only.")
                    if get_yes_no("Do you have a valid prescription? (y/n): ") != "y":
                        print(f"Sorry, a prescription is required for {medicine.name}.")
                    else:
                        try:
                            cart.add(medicine, quantity)
                            print(f"Added {quantity} x {medicine.name} to your cart.")
                        except (InsufficientStockError, ValueError) as error:
                            print(error)
                else:
                    try:
                        cart.add(medicine, quantity)
                        print(f"Added {quantity} x {medicine.name} to your cart.")
                    except (InsufficientStockError, ValueError) as error:
                        print(error)
        elif choice == 4:
            _view_cart(cart, inventory, billing)
        elif choice == 5:
            if cart.is_empty():
                print("Your cart is empty.")
            else:
                _view_cart(cart, inventory, billing)
                code = get_non_empty_input("\nEnter item code to modify: ")
                medicine = inventory.find(code)
                if code not in cart.items or medicine is None:
                    print("Item not found in cart.")
                else:
                    print("1. Update quantity")
                    print("2. Remove item")
                    print("3. Back")
                    action = get_integer("Enter choice: ")
                    if action == 1:
                        try:
                            cart.update(medicine, get_integer("New quantity: "))
                            print("Cart quantity updated.")
                        except (InsufficientStockError, ValueError) as error:
                            print(error)
                    elif action == 2:
                        cart.remove(code)
                        print("Item removed from cart.")
        elif choice == 6:
            if cart.is_empty():
                print("Your cart is empty.")
            else:
                snapshot = [
                    (inventory.find(code), quantity)
                    for code, quantity in cart.items.items()
                    if inventory.find(code) is not None
                ]
                totals_before = billing.calculate(cart, inventory.medicines)
                try:
                    order_no = sales.place_order(cart)
                except InsufficientStockError as error:
                    print(error)
                else:
                    print("\n------ MediQuick Bill ------")
                    print(f"Order No: {order_no}\n")
                    for medicine, quantity in snapshot:
                        if medicine:
                            print(
                                f"{medicine.name:<30} "
                                f"{quantity} x {medicine.price:.2f} "
                                f"{quantity * medicine.price:.2f}"
                            )
                    print("-" * 50)
                    print(f"{'Subtotal':<35} Rs.{totals_before['subtotal']:.2f}")
                    print(f"{'GST (12%)':<35} Rs.{totals_before['gst']:.2f}")
                    print("-" * 50)
                    print(f"{'Grand Total':<35} Rs.{totals_before['total']:.2f}")
                    print("-" * 50)
                    print("Thank you! Collect at the counter.")
        elif choice == 7:
            break
        else:
            print("Invalid choice. Please choose from 1 to 7.")
