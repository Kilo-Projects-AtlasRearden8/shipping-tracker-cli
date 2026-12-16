"""Local JSON storage for shipments."""

from __future__ import annotations

import json
import os
from typing import Iterable

from .models import Shipment

DEFAULT_PATH = "shipments.json"


def load(path: str = DEFAULT_PATH) -> list[Shipment]:
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    return [Shipment(**item) for item in data]


def save(shipments: Iterable[Shipment], path: str = DEFAULT_PATH) -> None:
    data = [shipment.to_dict() for shipment in shipments]
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)
