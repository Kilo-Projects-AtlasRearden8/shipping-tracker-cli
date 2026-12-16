"""Offline shipment status logic."""

from __future__ import annotations

_DELIVERED = (
    "delivered",
    "delivery complete",
    "delivered to mailbox",
    "delivered to front door",
    "delivered to porch",
)

_IN_TRANSIT = (
    "in transit",
    "transit",
    "out for delivery",
    "on the way",
    "processing",
    "accepted",
    "picked up",
    "out-for-delivery",
)

_PENDING = (
    "pending",
    "pre-shipment",
    "label created",
    "shipment info received",
    "label printed",
)

_EXCEPTION = (
    "exception",
    "delay",
    "delivery delay",
    "failure",
    "address issue",
    "undeliverable",
)

_CATEGORIES = (
    ("delivered", _DELIVERED),
    ("in_transit", _IN_TRANSIT),
    ("pending", _PENDING),
    ("exception", _EXCEPTION),
)


def _matches(value: str, terms: tuple[str, ...]) -> bool:
    return any(term in value for term in terms)


def classify(status: str) -> str:
    """Classify a raw carrier status string into a stable category.

    Returns one of: delivered, in_transit, pending, exception, unknown.
    Works fully offline with no network or API keys.
    """
    value = (status or "").strip().lower()
    if not value:
        return "unknown"
    for category, terms in _CATEGORIES:
        if _matches(value, terms):
            return category
    return "unknown"


def is_delivered(status: str) -> bool:
    return classify(status) == "delivered"


def needs_attention(status: str) -> bool:
    return classify(status) in {"exception", "unknown"}
