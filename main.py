"""Cold-email subject line formula entry.

Writes one reusable fill-in subject-line formula plus one filled
example to /output/entry.txt. Deterministic: same bytes every run.
"""

import os

ENTRY = (
    "Formula: [Name], [specific leak] costing [Company] "
    "~[amount]/mo \u2014 fix in [timeframe]?\n"
    "Example: Maya, cart drop-offs costing Northwind "
    "~$18k/mo \u2014 fix in 2 weeks?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
