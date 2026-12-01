"""Inventory business rules."""

from typing import List, Optional

from MediQuick.models.medicine import DuplicateMedicineError, Medicine
from MediQuick.repositories.medicine_repository import MedicineRepository


class InventoryService:
    """Coordinates medicine inventory operations."""

    CATEGORIES = ["Tablets", "Syrups", "First Aid", "Wellness"]
    LOW_STOCK_LIMIT = 10

    def __init__(self, repository: MedicineRepository) -> None:
        self.repository = repository
        self.medicines: List[Medicine] = repository.load_all()

    def find(self, code: str) -> Optional[Medicine]:
        """Find a medicine by code, ignoring letter case."""
        return next(
            (item for item in self.medicines if item.code.lower() == code.lower()),
            None,
        )

    def search(self, name: str) -> List[Medicine]:
        """Search medicines by a partial name, ignoring letter case."""
        needle = name.lower()
        return [item for item in self.medicines if needle in item.name.lower()]

    def add(self, medicine: Medicine) -> None:
        """Add a medicine and persist the inventory."""
        if self.find(medicine.code):
            raise DuplicateMedicineError("Item code already exists.")
        self.medicines.append(medicine)
        self.repository.save_all(self.medicines)

    def update(self, medicine: Medicine) -> None:
        """Persist changes made to an existing medicine."""
        self.repository.save_all(self.medicines)

    def remove(self, code: str) -> bool:
        """Remove a medicine and persist the inventory."""
        medicine = self.find(code)
        if medicine is None:
            return False
        self.medicines.remove(medicine)
        self.repository.save_all(self.medicines)
        return True

    def low_stock(self) -> List[Medicine]:
        """Return medicines with fewer than ten units."""
        return [
            medicine for medicine in self.medicines
            if medicine.stock < self.LOW_STOCK_LIMIT
        ]

