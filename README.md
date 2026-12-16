# shipping-tracker-cli

A friendly, local-first command-line tool for tracking eBay and Amazon shipments. Record each order's carrier, tracking number, ship date, and delivery status in a simple JSON file on your own computer, then export everything to CSV whenever you need it.

No API keys. No accounts. No internet required. Your data stays on your machine.

Built by Asdale Dynamics, LLC — beginner-friendly tools for resellers, authors, and small business owners. Credit: Asdale Dynamics, LLC.

## Who this is for

If you sell on eBay and Amazon, you probably already know the hassle: your shipments are scattered across two dashboards, and there's no single place to see what's shipped, what's in transit, and what's already delivered. This tool gives you one simple list, stored locally, that works whether you're tracking three orders or three hundred.

It's written for beginners: plain English, step-by-step commands, no jargon, nothing to configure.

## What it tracks

For each shipment you record:

- **Order** — your eBay or Amazon order number
- **Carrier** — UPS, USPS, FedEx, etc.
- **Tracking number** — the carrier's tracking ID
- **Ship date** — when it went out (YYYY-MM-DD)
- **Delivery status** — the carrier's latest status, in your own words

The tool classifies each status into a simple category (delivered, in transit, pending, exception, or unknown) so you can tell at a glance what needs your attention.

## Installation

There is nothing to install beyond Python. This project requires Python 3.8 or later and uses only the standard library.

```bash
# Clone or download this folder, then open it
cd shipping-tracker-cli
```

## Usage

Run every command from the project folder:

```bash
python3 -m shipping_tracker <command> [options]
```

### Add a shipment

```bash
python3 -m shipping_tracker add \
  --order "EBAY-12345" \
  --carrier UPS \
  --tracking "1Z9999999999999999" \
  --ship-date "2026-12-10" \
  --status "In Transit"
```

### List all tracked shipments

```bash
python3 -m shipping_tracker list
```

Example output:

```text
2026-12-10 | EBAY-12345 | UPS | 1Z9999999999999999 | In Transit
2026-12-11 | AMZ-67890 | USPS | 9400100000000000000000 | Delivered
```

### Check one tracking number

```bash
python3 -m shipping_tracker status --tracking "1Z9999999999999999"
```

Example output:

```text
Order: EBAY-12345
Carrier: UPS
Tracking: 1Z9999999999999999
Ship date: 2026-12-10
Raw status: In Transit
Category: in_transit
```

### Export to CSV

```bash
python3 -m shipping_tracker export --output shipments.csv
```

This writes every shipment to `shipments.csv` with columns: `order`, `carrier`, `tracking_number`, `ship_date`, `status`.

### Where data lives

Shipments are saved to `shipments.json` in the folder where you run the commands. You can back it up, move it, or open it in any text editor. To use a different file, add `--storage /path/to/file.json` to any command.

## Commands at a glance

| Command | What it does |
|---------|--------------|
| `add` | Save a new shipment |
| `list` | Show every tracked shipment |
| `status` | Look up one tracking number and its category |
| `export` | Write all shipments to a CSV file |

Every command also accepts `--storage` to pick a different JSON file.

## Tests

The status-classification logic is fully tested and runs offline:

```bash
python3 -m pytest
```

You should see all tests pass with no network access needed.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

## Credit

Asdale Dynamics, LLC — beginner-friendly AI education, books, guides, and practical tools for resellers, authors, and small business owners. https://dylanasdale.github.io
