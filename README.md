# shipping-tracker-cli

Local-first Python CLI for tracking eBay and Amazon shipments. Record order, carrier, tracking number, ship date, and delivery status in a local JSON file, then export to CSV. No API keys, no accounts, no network required.

Built and maintained by Asdale Dynamics, LLC (Indiana). Credit: Asdale Dynamics, LLC.

## Usage

Run from the repository root:

```bash
# Add a shipment
python3 -m shipping_tracker add \
  --order "EBAY-12345" \
  --carrier UPS \
  --tracking "1Z9999999999999999" \
  --ship-date "2026-12-10" \
  --status "In Transit"

# Add another shipment
python3 -m shipping_tracker add \
  --order "AMZ-67890" \
  --carrier USPS \
  --tracking "9400100000000000000000" \
  --ship-date "2026-12-11" \
  --status "Delivered"

# List all tracked shipments
python3 -m shipping_tracker list

# Check the status of one tracking number
python3 -m shipping_tracker status --tracking "1Z9999999999999999"

# Export all shipments to CSV
python3 -m shipping_tracker export --output shipments.csv
```

Data is stored locally in `shipments.json` in the current folder unless `--storage` points elsewhere.

## Commands

| Command | Purpose |
|---------|---------|
| `add` | Add a shipment (order, carrier, tracking, ship date, status) |
| `list` | List all tracked shipments |
| `status` | Show the classified status for one tracking number |
| `export` | Export all shipments to a CSV file |

## Tests

Run the offline test suite:

```bash
python3 -m pytest
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

## Credit

Asdale Dynamics, LLC — beginner-friendly AI education, books, guides, and practical tools. https://dylanasdale.github.io
