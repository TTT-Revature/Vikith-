"""CSV persistence for medicines."""

import csv
import os
from pathlib import Path
from typing import Iterable, List

from MediQuick.models.medicine import Medicine


class MedicineRepository:
    """Reads and writes medicine records in a CSV file."""

    FIELD_NAMES = ["code", "name", "category", "price", "stock", "rx"]

    def __init__(self, file_path: str | Path) -> None:
        self.file_path = Path(file_path)

    def load_all(self) -> List[Medicine]:
        """Load all medicines, returning an empty list if the file is missing."""
        if not self.file_path.exists():
            return []

        medicines: List[Medicine] = []
        with self.file_path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                medicines.append(Medicine(
                    code=row["code"],
                    name=row["name"],
                    category=row["category"],
                    price=float(row["price"]),
                    stock=int(row["stock"]),
                    rx=row["rx"],
                ))
        return medicines

    def save_all(self, medicines: Iterable[Medicine]) -> None:
        """Replace the medicine CSV with the supplied records."""
        os.makedirs(self.file_path.parent, exist_ok=True)
        with self.file_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=self.FIELD_NAMES)
            writer.writeheader()
            for medicine in medicines:
                writer.writerow({
                    "code": medicine.code,
                    "name": medicine.name,
                    "category": medicine.category,
                    "price": medicine.price,
                    "stock": medicine.stock,
                    "rx": medicine.rx,
                })

