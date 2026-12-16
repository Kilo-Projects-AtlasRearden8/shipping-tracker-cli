Problem: eBay and Amazon resellers track shipments across two platforms with no single list. A seller who shipped a laptop via UPS on Dec 10 and a book via USPS on Dec 11 must log into each dashboard, find each order, copy each tracking number, and check carrier status manually—often forgetting whether a package delivered because status lives only inside each platform UI with no export, reminders, or unified view.
Who: small eBay/Amazon resellers and side-hustle sellers (e.g., Dylan Asdale's reselling audience).
Today: they track shipments in platform dashboards or from memory, which hurts because orders slip between platforms, there is no unified export, and no offline status logic.
Alternatives: 1) AfterShip—a SaaS tracking API requiring account and API keys, not local-first, paid at scale. 2) ShipStation—a paid multi-carrier shipping platform requiring an account and keys, overkill for simple tracking. Both lack simple local JSON storage plus CSV export with offline status logic.
Why this wins: local-first Python CLI, no keys or accounts, one JSON file, CSV export, offline status logic tests, MIT licensed, beginner-friendly for resellers.
VERDICT: BUILD
