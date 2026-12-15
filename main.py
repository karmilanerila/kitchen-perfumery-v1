"""Kitchen Perfumery entry: an inspired-by La Vie Est Belle recipe.

The recipe was chosen from a Best-of-15 set spanning five mechanism
families (classic pyramid, gourmand spine, iris spine, round-gram
beginner, test batch, wear timeline, correction swaps, safety-forward,
two-stage maceration, percent-plus-grams, kitchen tools, light EDT,
extrait, story scene, sniff checkpoints), scored by a strict judge on
the five published criteria. The shipped text is a hybrid of the four
joint-top candidates: percent-plus-grams structure, supplier-limit and
allergen-label safety, day 7/14/21 sniff checkpoints, and a one-line
wear arc. See REPORT.md for the evidence.

This program assembles the entry from its weighed parts, checks the
arithmetic (oils sum to 6.00g, batch sums to 30.00g, gate 1-800
characters), and writes it to the output directory.
"""

import os

# (layer, share of oils, [(note, grams), ...]) in weighing order:
# base first so the heavy notes dissolve under everything else,
# top last so the bright fruit is not dulled by long stirring.
LAYERS = [
    ("base", 45, [("praline", 1.10), ("vanilla", 0.80),
                  ("patchouli", 0.40), ("tonka bean", 0.40)]),
    ("heart", 33, [("iris", 0.80), ("jasmine", 0.70),
                   ("orange blossom", 0.50)]),
    ("top", 22, [("pear", 0.70), ("blackcurrant", 0.60)]),
]

OILS_G = 6.00
ETHANOL_G = 24.00
BATCH_G = 30.00


def layer_text(name, share, notes):
    parts = ", ".join("%s %.2fg" % (note, grams) for note, grams in notes)
    label = {"base": "base first", "heart": "Heart", "top": "Top last"}[name]
    return "%s (%d%%): %s." % (label, share, parts)


def build_entry():
    oils = sum(grams for _, _, notes in LAYERS for _, grams in notes)
    assert abs(oils - OILS_G) < 1e-9, oils
    assert abs(OILS_G + ETHANOL_G - BATCH_G) < 1e-9
    shares = sum(share for _, share, _ in LAYERS)
    assert shares == 100, shares
    # Every public note must be worked, none invented beyond the brief.
    worked = {note for _, _, notes in LAYERS for note, _ in notes}
    public = {"blackcurrant", "pear", "iris", "jasmine", "orange blossom",
              "praline", "vanilla", "patchouli", "tonka bean"}
    assert worked == public, worked ^ public
    # Smallest amount stays weighable on a kitchen scale.
    assert min(g for _, _, notes in LAYERS for _, g in notes) >= 0.40
    sentences = [
        "La Vie Est Belle-inspired kitchen EDP, 30g at 20%: 6.00g "
        "cosmetic-grade oils + 24.00g perfumer's ethanol (96%); check "
        "each supplier's skin-use limit first.",
        "Weigh on a 0.01g scale, " + layer_text(*LAYERS[0]),
        layer_text(*LAYERS[1]),
        layer_text(*LAYERS[2]),
        "Add ethanol, shake 1 minute.",
        "Rest cool and dark; sniff a paper strip on days 7, 14, 21, "
        "shaking daily in week 1: alcohol sting gone and praline-iris "
        "merged means ready.",
        "Chill 24h, coffee-filter into a spray bottle, label name, "
        "date, allergens.",
        "Juicy pear opens, iris-jasmine glows, warm praline stays.",
        "Patch-test one spray on your inner forearm and wait 24h "
        "before wearing.",
    ]
    return " ".join(sentences)


def main():
    entry = build_entry()
    if not 1 <= len(entry) <= 800:
        raise ValueError("entry outside the 1-800 character gate")
    if not entry.strip():
        raise ValueError("entry is only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    os.chmod(path, 0o644)
    print(entry)
    print("chars:", len(entry))


if __name__ == "__main__":
    main()
