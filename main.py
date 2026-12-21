"""Write an original Good Girl-inspired kitchen perfume recipe entry."""

import os

TITLE = "Midnight Heel: Good Girl-Inspired Kitchen Perfume"

# Grams for every ingredient; these sum to exactly 30.00 g.
INGREDIENTS = [
    ("perfumer's alcohol", 24.60),
    ("vanilla", 1.10),
    ("tuberose", 0.95),
    ("tonka bean", 0.85),
    ("jasmine sambac", 0.75),
    ("cacao", 0.70),
    ("coffee", 0.60),
    ("almond", 0.45),
]

ENTRY = """Midnight Heel: Good Girl-Inspired Kitchen Perfume (30.00 g)
Original beginner blend from the public notes only—not Carolina Herrera's proprietary formula.
Weigh on a 0.01 g scale (cosmetic-grade materials): perfumer's alcohol 24.60 g; vanilla 1.10 g; tuberose 0.95 g; tonka bean 0.85 g; jasmine sambac 0.75 g; cacao 0.70 g; coffee 0.60 g; almond 0.45 g. Total: 30.00 g (18% concentrate).
1) In a clean amber glass bottle, add vanilla, tonka and cacao; swirl 1 minute. Add tuberose and jasmine sambac, then coffee and almond last. Cap, rest 24 hours.
2) Add alcohol slowly, cap, shake 30 seconds. Label with date.
3) Macerate 14 days cool and dark, shaking gently daily for 7 days, then leave still. If hazy, chill 2 hours and filter (unbleached coffee filter) into a spray bottle. Cure 3 more days before use (18 days total).
Patch test: apply 1 drop to inner elbow; wait 24-48 hours. Do not use if red, itchy or sore. Avoid eyes, broken skin and flames; never ingest. Stop if irritation occurs."""


def main() -> None:
    total = round(sum(grams for _, grams in INGREDIENTS), 2)
    assert total == 30.00, total
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
