"""Write the Good Girl-inspired kitchen perfumery recipe entry."""

import os

ENTRY = """Good Girl, Inspired — Kitchen Perfume (30.00 g)
Original beginner blend from the public notes only; not the proprietary formula.
Weigh on a 0.01 g scale (cosmetic-grade oils/absolutes): perfumer's alcohol 24.30 g; vanilla 1.20 g; tuberose 1.00 g; tonka bean 0.90 g; jasmine sambac 0.80 g; cacao 0.80 g; coffee 0.60 g; almond 0.40 g. Total 30.00 g (19% concentrate).
In a clean glass bottle mix base first—vanilla, tonka, cacao—then tuberose and jasmine sambac (bright floral heart), last coffee and almond so their sharper opening stays clear. Cap, roll gently 1 minute, rest 24 hours.
Add alcohol, cap, shake 30 seconds. Macerate cool and dark 14 days, shaking briefly daily for 7 days, then leave still. If cloudy, chill 2 hours and filter (unbleached coffee filter) into a spray bottle. Cure 3 more days before wearing: 18 days total.
Patch test: 1 drop on inner elbow, wait 24-48 hours; skip if red, itchy or sore. Avoid eyes, broken skin, flames; do not ingest. Stop if irritation occurs."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    main()
