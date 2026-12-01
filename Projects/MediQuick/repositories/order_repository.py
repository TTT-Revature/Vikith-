"""CSV persistence for completed orders."""

import csv
import os
from pathlib import Path
from typing import Dict, Iterable, List

from MediQuick.models.order import OrderLine


class OrderRepository:
    """Reads and appends order lines in a CSV file."""

    FIELD_NAMES = [
        "order_no", "code", "name", "qty", "unit_price", "line_total"
    ]

    def __init__(self, file_path: str | Path) -> None:
        self.file_path = Path(file_path)

    def load_all(self) -> List[Dict[str, str]]:
        """Load all order rows."""
        if not self.file_path.exists():
            return []
        with self.file_path.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))

    def append(self, order_no: int, lines: Iterable[OrderLine]) -> None:
        """Append the supplied order lines."""
        os.makedirs(self.file_path.parent, exist_ok=True)
        needs_header = not self.file_path.exists() or self.file_path.stat().st_size == 0
        with self.file_path.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=self.FIELD_NAMES)
            if needs_header:
                writer.writeheader()
            for line in lines:
                writer.writerow({
                    "order_no": order_no,
                    "code": line.code,
                    "name": line.name,
                    "qty": line.quantity,
                    "unit_price": line.unit_price,
                    "line_total": line.line_total,
                })
