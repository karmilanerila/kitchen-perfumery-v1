"""Write the Kitchen Perfumery recipe entry text."""

import os

ENTRY = (
    "Libre-inspired kitchen perfume, 30g bottle (original, not the "
    "proprietary formula). Tare a glass beaker on a 0.01g scale; work "
    "away from flame. TOP (first 15 min): lavender 1.20g, mandarin "
    "0.60g, blackcurrant accord 0.25g, petitgrain 0.35g. HEART (next "
    "hours): lavender carries through, orange blossom 0.70g, jasmine "
    "0.50g. BASE (dry-down): musk accord 0.40g, vanilla 0.30g, "
    "cedarwood 0.35g, ambergris accord 0.15g. Weigh base, then heart, "
    "then top; stir 30 seconds. Add perfumer's alcohol 25.20g (total "
    "30.00g), funnel into spray bottle, shake 10 seconds. Macerate 14 "
    "days dark, shake daily 7 days, rest 48 hours; test on paper. "
    "Patch-test one spray on inner elbow, wait 24 hours; do not wear "
    "if it itches, burns or reddens."
)


def main():
    # Gate: the entry text must be 1-800 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
