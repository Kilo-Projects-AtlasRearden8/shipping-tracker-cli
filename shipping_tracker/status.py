"""Offline shipment status logic."""

from __future__ import annotations

_DELIVERED = {
    "delivered",
    "delivery complete",
    "delivered to mailbox",
    "delivered to front door",
    "delivered to porch",
}

_IN_TRANSIT = {
    "in transit",
    "transit",
    "out for delivery",
    "on the way",
    "processing",
    "accepted",
    "picked up",
    "out-for-delivery",
}

_PENDING = {
    "pending",
    "pre-shipment",
    "label created",
    "shipment info received",
    "label printed",
}

_EXCEPTION = {
    "exception",
    "delay",
    "delivery delay",
    "failure",
    "address issue",
    "undeliverable",
}


def classify(status: str) -> str:
    """Classify a raw carrier status string into a stable category.

    Returns one of: delivered, in_transit, pending, exception, unknown.
    Works fully offline with no network or API keys.
    """
    value = (status or "").strip().lower()
    if not value:
        return "unknown"
    if value in _DELIVERED or any(word in value for word in _DELIVERED):
        return "delivered"
    if any(word in value for word in _IN_TRANSIT):
        return "in_transit"
    if any(word in value for word in _PENDING):
        return "pending"
    if any(word in value for word in _EXCEPTION):
        return "exception"
    return "unknown"


def is_delivered(status: str) -> bool:
    return classify(status) == "delivered"


def needs_attention(status: str) -> bool:
    return classify(status) in {"exception", "unknown"}
