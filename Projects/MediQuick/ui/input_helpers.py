"""Validated console input helpers."""


def get_non_empty_input(prompt: str) -> str:
    """Read a non-empty text value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Entry cannot be blank. Please try again.")


def get_integer(prompt: str) -> int:
    """Read a whole number."""
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Please enter a whole number.")


def get_positive_price(prompt: str) -> float:
    """Read a price greater than zero."""
    while True:
        try:
            price = float(input(prompt).strip())
            if price <= 0:
                print("Price must be above zero.")
                continue
            return price
        except ValueError:
            print("Please enter a valid price.")


def get_non_negative_integer(prompt: str) -> int:
    """Read a stock quantity that is not negative."""
    while True:
        try:
            stock = int(input(prompt).strip())
            if stock < 0:
                print("Stock cannot be negative.")
                continue
            return stock
        except ValueError:
            print("Please enter a whole number.")


def get_yes_no(prompt: str) -> str:
    """Read a y or n response."""
    while True:
        value = input(prompt).strip().lower()
        if value in ("y", "n"):
            return value
        print("Please enter y or n.")

