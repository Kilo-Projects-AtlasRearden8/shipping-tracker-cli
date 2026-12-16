"""Command line interface for the shipment tracker."""

from __future__ import annotations

import argparse
import csv
import sys
from typing import List, Optional

from .models import Shipment
from .status import classify, is_delivered, needs_attention
from .storage import DEFAULT_PATH, load, save


def _add(args: argparse.Namespace) -> int:
    shipments = load(args.storage)
    shipment = Shipment(
        order=args.order,
        carrier=args.carrier,
        tracking_number=args.tracking,
        ship_date=args.ship_date,
        status=args.status,
    )
    shipments.append(shipment)
    save(shipments, args.storage)
    print(f"Added tracking {args.tracking} for order {args.order}")
    return 0


def _list(args: argparse.Namespace) -> int:
    shipments = load(args.storage)
    if not shipments:
        print("No shipments tracked yet.")
        return 0
    for shipment in shipments:
        print(
            f"{shipment.ship_date} | {shipment.order} | {shipment.carrier} | "
            f"{shipment.tracking_number} | {shipment.status}"
        )
    return 0


def _status(args: argparse.Namespace) -> int:
    shipments = load(args.storage)
    matches = [s for s in shipments if s.tracking_number == args.tracking]
    if not matches:
        print(f"No shipment found with tracking {args.tracking}")
        return 1
    shipment = matches[0]
    category = classify(shipment.status)
    print(f"Order: {shipment.order}")
    print(f"Carrier: {shipment.carrier}")
    print(f"Tracking: {shipment.tracking_number}")
    print(f"Ship date: {shipment.ship_date}")
    print(f"Raw status: {shipment.status}")
    print(f"Category: {category}")
    if is_delivered(shipment.status):
        print("Delivery status: delivered")
    if needs_attention(shipment.status):
        print("Needs attention: yes")
    return 0


def _export(args: argparse.Namespace) -> int:
    shipments = load(args.storage)
    with open(args.output, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["order", "carrier", "tracking_number", "ship_date", "status"])
        for shipment in shipments:
            writer.writerow(
                [
                    shipment.order,
                    shipment.carrier,
                    shipment.tracking_number,
                    shipment.ship_date,
                    shipment.status,
                ]
            )
    print(f"Exported {len(shipments)} shipments to {args.output}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="shipping-tracker",
        description="Local-first CLI for tracking eBay and Amazon shipments.",
    )
    parser.add_argument(
        "--storage",
        default=DEFAULT_PATH,
        help=f"Path to the local JSON storage file (default: {DEFAULT_PATH})",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="Add a shipment")
    add.add_argument("--order", required=True)
    add.add_argument("--carrier", required=True)
    add.add_argument("--tracking", required=True)
    add.add_argument("--ship-date", required=True, help="Ship date in YYYY-MM-DD format")
    add.add_argument("--status", required=True)
    add.set_defaults(func=_add)

    list_parser = sub.add_parser("list", help="List tracked shipments")
    list_parser.set_defaults(func=_list)

    status_parser = sub.add_parser("status", help="Show status for a tracking number")
    status_parser.add_argument("--tracking", required=True)
    status_parser.set_defaults(func=_status)

    export_parser = sub.add_parser("export", help="Export shipments to CSV")
    export_parser.add_argument("--output", required=True, help="Output CSV path")
    export_parser.set_defaults(func=_export)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
