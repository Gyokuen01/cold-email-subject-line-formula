"""Write the cold-email subject-line formula entry.

The formula names the recipient, a specific leak, what that leak costs
the company each month, and a timeframe for fixing it. The example
fills every slot in the same order, so a sender can swap in their own
name, leak, company, amount, and timeframe without changing the shape.
"""

import os

FORMULA = (
    "Formula: [Name], [specific leak] costing [Company] "
    "~[amount]/mo — fix in [timeframe]?"
)
EXAMPLE = (
    "Example: Maya, cart drop-offs costing Northwind "
    "~$18k/mo — fix in 2 weeks?"
)
ENTRY = FORMULA + "\n" + EXAMPLE


def validate(entry):
    """Check the entry stays inside the gate and the example fills the slots."""
    assert 1 <= len(entry) <= 280, "entry must be 1-280 characters"
    assert len(entry.split()) < 40, "entry must stay under 40 words"
    for slot in ("[Name]", "[specific leak]", "[Company]", "[amount]", "[timeframe]"):
        assert slot in FORMULA, f"formula is missing the {slot} slot"
    for filled in ("Maya", "cart drop-offs", "Northwind", "~$18k/mo", "2 weeks"):
        assert filled in EXAMPLE, f"example does not fill in {filled!r}"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
