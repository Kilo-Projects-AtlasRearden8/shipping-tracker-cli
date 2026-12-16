"""Tests for offline shipment status logic."""

from shipping_tracker.status import classify, is_delivered, needs_attention


def test_classify_delivered():
    assert classify("Delivered") == "delivered"
    assert classify("delivery complete") == "delivered"
    assert classify("Delivered to front door") == "delivered"


def test_classify_in_transit():
    assert classify("In Transit") == "in_transit"
    assert classify("Out for Delivery") == "in_transit"
    assert classify("Picked up") == "in_transit"


def test_classify_pending():
    assert classify("Pending") == "pending"
    assert classify("Label created") == "pending"
    assert classify("Pre-shipment") == "pending"


def test_classify_exception():
    assert classify("Exception") == "exception"
    assert classify("Delivery delay") == "exception"
    assert classify("Address issue") == "exception"


def test_classify_unknown():
    assert classify("") == "unknown"
    assert classify("   ") == "unknown"
    assert classify("something weird") == "unknown"


def test_is_delivered():
    assert is_delivered("Delivered") is True
    assert is_delivered("In Transit") is False


def test_needs_attention():
    assert needs_attention("Exception") is True
    assert needs_attention("weird status") is True
    assert needs_attention("Delivered") is False
