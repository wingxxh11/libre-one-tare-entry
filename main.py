"""Write an original Libre-inspired kitchen perfume recipe.

The mechanism is a cumulative scale ladder: the bottle is tared
once, then every ingredient is added until the scale shows the
printed running total, and perfumer's alcohol tops the bottle to
exactly 20.00g. The scale reading is the checklist, so a beginner
never repeats tare arithmetic or loses count. Fragrance is 3.00g
(15%) plus 17.00g alcohol; the smallest amount is 0.10g, easy on
a 0.01g kitchen scale.
"""

import os

TEXT = (
    "One Tare, Then Follow the Scale - original Libre-inspired "
    "perfume, one 20.00g bottle, 15% fragrance.\n"
    "Put the bottle on a 0.01g scale; tare once. Add each "
    "oil/accord until the scale reads the bracket:\n"
    "Top: lavender 0.40g (0.40), mandarin 0.35g (0.75), "
    "blackcurrant 0.15g (0.90), petitgrain 0.20g (1.10).\n"
    "Heart: lavender 0.30g (1.40), orange blossom 0.50g (1.90), "
    "jasmine 0.25g (2.15).\n"
    "Base: musk 0.35g (2.50), vanilla 0.25g (2.75), cedar 0.15g "
    "(2.90), ambergris accord 0.10g (3.00).\n"
    "Add perfumer's alcohol until the scale reads 20.00g "
    "(17.00g). Cap, shake 10 seconds, label/date it. Rest dark "
    "14 days, shaking on days 2, 7 and 14: bright "
    "lavender-citrus, orange blossom and jasmine over warm musk "
    "and vanilla.\n"
    "Patch test: dab inside one elbow, wait 24 hours; do not "
    "wear if skin reddens or itches."
)

# (ingredient, grams added, cumulative scale reading)
LADDER = [
    ("lavender", 0.40, 0.40),
    ("mandarin", 0.35, 0.75),
    ("blackcurrant", 0.15, 0.90),
    ("petitgrain", 0.20, 1.10),
    ("lavender", 0.30, 1.40),
    ("orange blossom", 0.50, 1.90),
    ("jasmine", 0.25, 2.15),
    ("musk", 0.35, 2.50),
    ("vanilla", 0.25, 2.75),
    ("cedar", 0.15, 2.90),
    ("ambergris", 0.10, 3.00),
]
ALCOHOL_G = 17.00
TOTAL_G = 20.00


def check() -> None:
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    running = 0.0
    for name, grams, reading in LADDER:
        running = round(running + grams, 2)
        assert abs(running - reading) < 1e-9, (name, running)
        assert name in TEXT.lower(), name
        assert f"{grams:.2f}g ({reading:.2f})" in TEXT, name
    assert abs(running + ALCOHOL_G - TOTAL_G) < 1e-9
    assert f"reads {TOTAL_G:.2f}g ({ALCOHOL_G:.2f}g)" in TEXT
    for label in ("Top:", "Heart:", "Base:"):
        assert label in TEXT, label
    assert "Patch test" in TEXT
    assert "14 days" in TEXT


def main() -> None:
    check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
