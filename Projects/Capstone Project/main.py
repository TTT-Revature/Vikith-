import csv
import os

MEDICINE_FILE = "medicines.csv"
ORDERS_FILE = "orders.csv"
STAFF_PASSWORD = "1234"
GST_RATE = 0.12

CATEGORIES = ["Tablets", "Syrups", "First Aid", "Wellness"]


class InsufficientStockError(Exception):
    pass

class Medicine:
    def __init__(self, code, name, category, price, stock, rx):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock
        self.rx = rx.upper()

    def is_available(self, quantity):
        return self.stock >= quantity

    def reduce_stock(self, quantity):
        if quantity > self.stock:
            raise InsufficientStockError(
                f"Only {self.stock} units of {self.name} are available."
            )
        self.stock -= quantity

    # Converts medicine information into a CSV row.
    def to_row(self):
        return [
            self.code,
            self.name,
            self.category,
            self.price,
            self.stock,
            self.rx
        ]


# Represents a customer's shopping cart.
class Cart:
    def __init__(self):
        self.items = {}

    # Adds a medicine to the cart or increases its quantity.
    def add(self, medicine, quantity):
        current_quantity = self.items.get(medicine.code, 0)
        new_quantity = current_quantity + quantity

        if new_quantity > medicine.stock:
            raise InsufficientStockError(
                f"Only {medicine.stock} units are available. "
                f"You already have {current_quantity} in your cart."
            )

        self.items[medicine.code] = new_quantity

    # Updates the quantity of an existing cart item.
    def update(self, medicine, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        if quantity > medicine.stock:
            raise InsufficientStockError(
                f"Only {medicine.stock} units are available."
            )

        self.items[medicine.code] = quantity

    # Removes a medicine from the cart.
    def remove(self, code):
        if code in self.items:
            del self.items[code]

    # Calculates the cart subtotal.
    def calculate_subtotal(self, pharmacy):
        subtotal = 0

        for code, quantity in self.items.items():
            medicine = pharmacy.find_medicine(code)
            if medicine:
                subtotal += medicine.price * quantity

        return subtotal

    # Calculates GST for the cart.
    def calculate_gst(self, pharmacy):
        return self.calculate_subtotal(pharmacy) * GST_RATE

    # Calculates the final total.
    def calculate_total(self, pharmacy):
        return (
            self.calculate_subtotal(pharmacy)
            + self.calculate_gst(pharmacy)
        )

    def is_empty(self):
        return len(self.items) == 0

    def clear(self):
        self.items.clear()


# Handles medicines, file storage, searching and reporting.
class Pharmacy:
    def __init__(self):
        self.medicines = []
        self.orders = []
        self.load_medicines()
        self.load_orders()

    def load_medicines(self):
        if not os.path.exists(MEDICINE_FILE):
            print("Medicines file not found. Starting with an empty list.")
            self.medicines = []
            return

        try:
            with open(MEDICINE_FILE, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    medicine = Medicine(
                        row["code"],
                        row["name"],
                        row["category"],
                        float(row["price"]),
                        int(row["stock"]),
                        row["rx"]
                    )
                    self.medicines.append(medicine)

        except (ValueError, KeyError) as error:
            print(f"Error loading medicines: {error}")

    def save_medicines(self):
        with open(MEDICINE_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                "code", "name", "category", "price", "stock", "rx"
            ])

            for medicine in self.medicines:
                writer.writerow(medicine.to_row())

    def load_orders(self):
        if not os.path.exists(ORDERS_FILE):
            self.orders = []
            return

        try:
            with open(ORDERS_FILE, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.orders = list(reader)

        except (ValueError, KeyError) as error:
            print(f"Error loading orders: {error}")


    def find_medicine(self, code):
        for medicine in self.medicines:
            if medicine.code.lower() == code.lower():
                return medicine
        return None

    # Searches medicines by partial name, ignoring case.
    def search_medicine(self, name):
        return [
            medicine for medicine in self.medicines
            if name.lower() in medicine.name.lower()
        ]

    # Adds a medicine to the inventory.
    def add_medicine(self, medicine):
        if self.find_medicine(medicine.code):
            raise ValueError("Item code already exists.")

        self.medicines.append(medicine)
        self.save_medicines()


    def remove_medicine(self, code):
        medicine = self.find_medicine(code)

        if medicine:
            self.medicines.remove(medicine)
            self.save_medicines()
            return True

        return False

    # Saves the individual order lines to orders.csv.
    def save_order(self, order_no, cart):
        file_exists = os.path.exists(ORDERS_FILE)
        file_has_data = file_exists and os.path.getsize(ORDERS_FILE) > 0

        with open(ORDERS_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if not file_has_data:
                writer.writerow([
                    "order_no", "code", "name", "qty",
                    "unit_price", "line_total"
                ])

            for code, quantity in cart.items.items():
                medicine = self.find_medicine(code)

                if medicine:
                    line_total = medicine.price * quantity

                    writer.writerow([
                        order_no,
                        medicine.code,
                        medicine.name,
                        quantity,
                        medicine.price,
                        line_total
                    ])

        self.load_orders()

    # Generates the next order number.
    def get_next_order_number(self):
        order_numbers = []

        for order in self.orders:
            try:
                order_numbers.append(int(order["order_no"]))
            except (ValueError, KeyError):
                continue

        if order_numbers:
            return max(order_numbers) + 1

        return 2001

    # Displays medicines grouped by category.
    def display_medicines(self):
        if not self.medicines:
            print("No medicines available.")
            return

        for category in CATEGORIES:
            print(f"\n===== {category} =====")

            category_items = [
                medicine for medicine in self.medicines
                if medicine.category == category
            ]

            if not category_items:
                print("No items in this category.")
                continue

            for medicine in category_items:
                stock_display = (
                    "Out of stock"
                    if medicine.stock == 0
                    else str(medicine.stock)
                )

                print(
                    f"{medicine.code} | {medicine.name} | "
                    f"₹{medicine.price:.2f} | Stock: {stock_display} | "
                    f"Prescription: {medicine.rx}"
                )

    # Displays medicines with fewer than 10 units in stock.
    def display_low_stock(self):
        low_stock_items = [
            medicine for medicine in self.medicines
            if medicine.stock < 10
        ]

        if not low_stock_items:
            print("No low-stock medicines.")
            return

        print("\n===== LOW STOCK =====")

        for medicine in low_stock_items:
            stock_display = (
                "Out of stock"
                if medicine.stock == 0
                else str(medicine.stock)
            )

            print(
                f"{medicine.code} | {medicine.name} | "
                f"Stock: {stock_display}"
            )

    # Displays sales summary and top three selling medicines.
    def display_sales_summary(self):
        if not self.orders:
            print("No sales recorded yet.")
            return

        unique_orders = set()
        total_sales = 0
        item_quantities = {}

        for order in self.orders:
            unique_orders.add(order["order_no"])

            try:
                quantity = int(order["qty"])
                line_total = float(order["line_total"])

                total_sales += line_total

                item_name = order["name"]
                item_quantities[item_name] = (
                    item_quantities.get(item_name, 0) + quantity
                )

            except (ValueError, KeyError):
                continue

        print("\n===== SALES SUMMARY =====")
        print(f"Number of orders: {len(unique_orders)}")
        print(f"Total sales: ₹{total_sales:.2f}")

        print("\n===== TOP 3 BEST-SELLING ITEMS =====")

        sorted_items = sorted(
            item_quantities.items(),
            key=lambda item: item[1],
            reverse=True
        )

        for rank, (name, quantity) in enumerate(sorted_items[:3], start=1):
            print(f"{rank}. {name} - {quantity} units sold")


def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Entry cannot be blank. Please try again.")

def get_integer(prompt):
    while True:
        value = input(prompt).strip()

        try:
            return int(value)
        except ValueError:
            print("Please enter a whole number.")


# Reads a positive price.
def get_positive_price(prompt):
    while True:
        value = input(prompt).strip()

        try:
            price = float(value)

            if price <= 0:
                print("Price must be above zero.")
                continue

            return price

        except ValueError:
            print("Please enter a valid price.")


# Reads a non-negative stock value.
def get_non_negative_integer(prompt):
    while True:
        value = input(prompt).strip()

        try:
            stock = int(value)

            if stock < 0:
                print("Stock cannot be negative.")
                continue

            return stock

        except ValueError:
            print("Please enter a whole number.")


# Reads and validates a Y/N input.
def get_yes_no(prompt):
    while True:
        value = input(prompt).strip().lower()

        if value in ("y", "n"):
            return value

        print("Please enter y or n.")


# Handles staff password authentication.
def staff_login():
    for attempt in range(3):
        password = input("Enter staff password: ")

        if password == STAFF_PASSWORD:
            print("Login successful.")
            return True

        remaining = 2 - attempt

        if remaining > 0:
            print(f"Incorrect password. {remaining} attempt(s) remaining.")
        else:
            print("Maximum attempts reached.")

    return False


# Adds a new medicine.
def add_medicine_menu(pharmacy):
    print("\n===== ADD MEDICINE =====")

    code = get_non_empty_input("Item code: ")

    if pharmacy.find_medicine(code):
        print("Item code already exists.")
        return

    name = get_non_empty_input("Medicine name: ")

    print("\nCategories:")
    for index, category in enumerate(CATEGORIES, start=1):
        print(f"{index}. {category}")

    while True:
        category_choice = get_integer("Choose category (1-4): ")

        if 1 <= category_choice <= 4:
            category = CATEGORIES[category_choice - 1]
            break

        print("Invalid category. Choose between 1 and 4.")

    price = get_positive_price("Price: ₹")
    stock = get_non_negative_integer("Stock: ")
    rx = get_yes_no("Prescription required? (y/n): ").upper()

    medicine = Medicine(code, name, category, price, stock, rx)

    try:
        pharmacy.add_medicine(medicine)
        print("Medicine added successfully.")

    except ValueError as error:
        print(error)


# Updates the price or stock of a medicine.
def update_medicine_menu(pharmacy):
    print("\n===== UPDATE MEDICINE =====")

    code = get_non_empty_input("Enter item code: ")
    medicine = pharmacy.find_medicine(code)

    if not medicine:
        print("Medicine not found.")
        return

    print(f"\nMedicine: {medicine.name}")
    print("1. Update price")
    print("2. Update stock")
    print("3. Update both")
    print("4. Back")

    choice = get_integer("Enter choice: ")

    if choice == 1:
        medicine.price = get_positive_price("New price: ₹")

    elif choice == 2:
        medicine.stock = get_non_negative_integer("New stock: ")

    elif choice == 3:
        medicine.price = get_positive_price("New price: ₹")
        medicine.stock = get_non_negative_integer("New stock: ")

    elif choice == 4:
        return

    else:
        print("Invalid choice.")
        return

    pharmacy.save_medicines()
    print("Medicine updated successfully.")

def remove_medicine_menu(pharmacy):
    print("\n===== REMOVE MEDICINE =====")

    code = get_non_empty_input("Enter item code: ")
    medicine = pharmacy.find_medicine(code)

    if not medicine:
        print("Medicine not found.")
        return

    print(f"Selected: {medicine.name}")

    confirmation = get_yes_no("Are you sure you want to remove it? (y/n): ")

    if confirmation == "y":
        pharmacy.remove_medicine(code)
        print("Medicine removed successfully.")
    else:
        print("Removal cancelled.")


# Displays the staff menu and processes staff choices.
def staff_menu(pharmacy):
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
            add_medicine_menu(pharmacy)

        elif choice == 2:
            update_medicine_menu(pharmacy)

        elif choice == 3:
            remove_medicine_menu(pharmacy)

        elif choice == 4:
            pharmacy.display_medicines()

        elif choice == 5:
            pharmacy.display_low_stock()

        elif choice == 6:
            pharmacy.display_sales_summary()

        elif choice == 7:
            break

        else:
            print("Invalid choice. Please choose from 1 to 7.")


# Displays search results.
def search_menu(pharmacy):
    print("\n===== SEARCH MEDICINE =====")

    name = get_non_empty_input("Enter medicine name: ")
    results = pharmacy.search_medicine(name)

    if not results:
        print("No medicines found.")
        return

    print("\n===== SEARCH RESULTS =====")

    for medicine in results:
        stock_display = (
            "Out of stock"
            if medicine.stock == 0
            else str(medicine.stock)
        )

        print(
            f"{medicine.code} | {medicine.name} | "
            f"{medicine.category} | ₹{medicine.price:.2f} | "
            f"Stock: {stock_display} | Rx: {medicine.rx}"
        )


# Displays all available medicines to customers.
def customer_view_menu(pharmacy):
    print("\n===== MEDICINE MENU =====")
    pharmacy.display_medicines()


# Adds medicine and quantity to a customer's cart.
def add_to_cart_menu(pharmacy, cart):
    print("\n===== ADD TO CART =====")

    code = get_non_empty_input("Item code: ")
    medicine = pharmacy.find_medicine(code)

    if not medicine:
        print("Medicine not found.")
        return

    if medicine.stock == 0:
        print("This medicine is out of stock.")
        return

    quantity = get_integer("Quantity: ")

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        return

    if quantity > medicine.stock:
        print(f"Only {medicine.stock} units are available.")
        return

    if medicine.rx == "Y":
        print(f"{medicine.code} is prescription-only.")

        prescription = get_yes_no(
            "Do you have a valid prescription? (y/n): "
        )

        if prescription != "y":
            print(
                f"Sorry, a prescription is required for {medicine.name}."
            )
            return

    try:
        cart.add(medicine, quantity)
        print(f"Added {quantity} x {medicine.name} to your cart.")

    except InsufficientStockError as error:
        print(error)


# Displays the current cart.
def view_cart_menu(pharmacy, cart):
    print("\n===== YOUR CART =====")

    if cart.is_empty():
        print("Your cart is empty.")
        return

    print(f"{'Name':<30} {'Qty':<5} {'Price':<10} {'Total':<10}")

    for code, quantity in cart.items.items():
        medicine = pharmacy.find_medicine(code)

        if medicine:
            line_total = medicine.price * quantity

            print(
                f"{medicine.name:<30} {quantity:<5} "
                f"{medicine.price:<10.2f} {line_total:<10.2f}"
            )

    print("-" * 60)
    print(f"Subtotal: ₹{cart.calculate_subtotal(pharmacy):.2f}")
    print(f"GST (12%): ₹{cart.calculate_gst(pharmacy):.2f}")
    print(f"Grand Total: ₹{cart.calculate_total(pharmacy):.2f}")


# Changes or removes an item from the cart.
def manage_cart_menu(pharmacy, cart):
    if cart.is_empty():
        print("Your cart is empty.")
        return

    view_cart_menu(pharmacy, cart)

    code = get_non_empty_input("\nEnter item code to modify: ")
    medicine = pharmacy.find_medicine(code)

    if code not in cart.items:
        print("Item not found in cart.")
        return

    print("1. Update quantity")
    print("2. Remove item")
    print("3. Back")

    choice = get_integer("Enter choice: ")

    if choice == 1:
        quantity = get_integer("New quantity: ")

        try:
            cart.update(medicine, quantity)
            print("Cart quantity updated.")

        except ValueError as error:
            print(error)

        except InsufficientStockError as error:
            print(error)

    elif choice == 2:
        cart.remove(code)
        print("Item removed from cart.")

    elif choice == 3:
        return

    else:
        print("Invalid choice.")


# Prints the bill and places the order.
def place_order_menu(pharmacy, cart):
    if cart.is_empty():
        print("Your cart is empty.")
        return

    # Validate every cart item before changing stock.
    for code, quantity in cart.items.items():
        medicine = pharmacy.find_medicine(code)

        if not medicine:
            print(f"Medicine {code} no longer exists.")
            return

        if quantity > medicine.stock:
            print(f"Insufficient stock for {medicine.name}.")
            return

    order_no = pharmacy.get_next_order_number()

    # Reduce stock for all items.
    try:
        for code, quantity in cart.items.items():
            medicine = pharmacy.find_medicine(code)
            medicine.reduce_stock(quantity)

    except InsufficientStockError as error:
        print(error)
        return

    pharmacy.save_medicines()
    pharmacy.save_order(order_no, cart)

    print("\n------ MediQuick Bill ------")
    print(f"Order No: {order_no}\n")

    for code, quantity in cart.items.items():
        medicine = pharmacy.find_medicine(code)
        line_total = medicine.price * quantity

        print(
            f"{medicine.name:<30} "
            f"{quantity} x {medicine.price:.2f} "
            f"{line_total:.2f}"
        )

    subtotal = cart.calculate_subtotal(pharmacy)
    gst = subtotal * GST_RATE
    grand_total = subtotal + gst

    print("-" * 50)
    print(f"{'Subtotal':<35} ₹{subtotal:.2f}")
    print(f"{'GST (12%)':<35} ₹{gst:.2f}")
    print("-" * 50)
    print(f"{'Grand Total':<35} ₹{grand_total:.2f}")
    print("-" * 50)
    print("Thank you! Collect at the counter.")

    cart.clear()


# Displays the customer menu.
def customer_menu(pharmacy):
    cart = Cart()

    while True:
        print("\n--- Customer Menu ---")
        print("1. View menu")
        print("2. Search")
        print("3. Add to cart")
        print("4. View cart")
        print("5. Place order")
        print("6. Back")

        choice = get_integer("Enter choice: ")

        if choice == 1:
            customer_view_menu(pharmacy)

        elif choice == 2:
            search_menu(pharmacy)

        elif choice == 3:
            add_to_cart_menu(pharmacy, cart)

        elif choice == 4:
            view_cart_menu(pharmacy, cart)

        elif choice == 5:
            place_order_menu(pharmacy, cart)

        elif choice == 6:
            break

        else:
            print("Invalid choice. Please choose from 1 to 6.")




def main():
    pharmacy = Pharmacy()

    while True:
        print("\n===== MediQuick =====")
        print("1. Staff")
        print("2. Customer")
        print("3. Exit")

        choice = get_integer("Enter choice: ")

        if choice == 1:
            if staff_login():
                staff_menu(pharmacy)

        elif choice == 2:
            customer_menu(pharmacy)

        elif choice == 3:
            print("Thank you for using MediQuick!")
            break

        else:
            print("Invalid choice. Please choose from 1 to 3.")


if __name__ == "__main__":
    main()
