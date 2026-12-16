"""Shipment tracking models."""

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass
class Shipment:
    order: str
    carrier: str
    tracking_number: str
    ship_date: str
    status: str

    def to_dict(self) -> dict:
        return asdict(self)
