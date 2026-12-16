# STATUS

## What was built

A local-first Python CLI for tracking eBay and Amazon shipments, built for Asdale Dynamics, LLC.

Features:
- `add` — record a shipment: order, carrier, tracking number, ship date, delivery status
- `list` — list all tracked shipments
- `status` — show a tracking number's raw status plus an offline classification (delivered, in_transit, pending, exception, unknown)
- `export` — write all shipments to a CSV file
- Local JSON storage (`shipments.json` by default), no API keys, no accounts, no network
- Offline status logic covered by pytest tests
- MIT License, copyright Asdale Dynamics, LLC

Files:
- `shipping_tracker/__init__.py` — package marker
- `shipping_tracker/__main__.py` — `python -m shipping_tracker` entry point
- `shipping_tracker/cli.py` — argparse CLI with add/list/status/export
- `shipping_tracker/models.py` — Shipment dataclass
- `shipping_tracker/status.py` — offline status classification logic
- `shipping_tracker/storage.py` — local JSON read/write
- `tests/test_status.py` — 7 pytest tests for status logic
- `README.md` — usage with copy-paste commands, credit to Asdale Dynamics, LLC
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `idea.md` — idea record with VERDICT: BUILD
- `STATUS.md` — this file

## How to run

```bash
# From the repository root
python3 -m shipping_tracker add --order EBAY-12345 --carrier UPS \
  --tracking 1Z9999999999999999 --ship-date 2026-12-10 --status "In Transit"
python3 -m shipping_tracker list
python3 -m shipping_tracker status --tracking 1Z9999999999999999
python3 -m shipping_tracker export --output shipments.csv

# Run tests
python3 -m pytest
```

## Verification results

- `python3 -m pytest`: 7 passed (all status logic tests, fully offline)
- CLI end-to-end verified: add two shipments, list, status lookup, CSV export all produce correct output
- `shipments.csv` contains the expected header and rows

## Known gaps

- Carrier status is entered manually; no live carrier API integration (intentional: no keys, local-first)
- Storage is a single JSON file; no concurrent-write locking or database backend
- No reminders, notifications, or scheduled checks
- CSV export overwrites the output file; no append mode
