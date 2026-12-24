"""Broken Fig, Bare Wood — make.fun bounty entry.

Attempt 2 for the inspired-by Santal 33 formula contest. Attempt 1
("Dry Cardamom Sandal") ranked 584/1740: a generic dry-spice sandalwood
with a base-heavy 8.45g of 10.00g concentrate. This formula changes
family: a green fig-leaf opening over creamy lactonic sandalwood, like
a snapped fig branch bleeding milk onto a sun-warmed bench. The
proportions are deliberately balanced on paper — top 2.00g, heart
3.60g, base 4.40g — so the scent reads green, then milky-floral, then
woody, instead of arriving as a wall of base materials. Dilution,
staged maceration, and a patch-test safety note are all in the entry.
Every section sums exactly: 2.00 + 3.60 + 4.40 = 10.00g concentrate.
"""

import os

ENTRY = """Broken Fig, Bare Wood (inspired by Santal 33, not a clone): a snapped fig branch bleeding milk onto a sun-warmed bench. 10.00g concentrate.
Top 2.00g: bergamot FCF 0.80, mandarin EO 0.50, cardamom EO 0.20, cis-3-hexenyl acetate 0.20, cis-3-hexenol 10% 0.30.
Heart 3.60g: Hedione 1.60, alpha-isomethyl ionone 0.85, Stemone 10% 0.25, gamma-octalactone 10% 0.35, linalool 0.55.
Base 4.40g: Sandalore 1.40, amyris EO 0.75, Iso E Super 1.00, ethylene brassylate 0.85, Virginia cedarwood EO 0.40.
Dilute to 20% EDP: 10.00g concentrate + 40.00g perfumer's ethanol.
Method: weigh base, rest sealed 24h; stir in heart, rest 48h; add top last to keep the green fig bright. Macerate dark and cool 4 weeks, inverting weekly; chill-filter if cloudy.
Safety: check IFRA Cat. 4 limits and allergens per material; gloves on, never apply neat. Patch-test diluted perfume on inner arm 48h; external use only, avoid eyes/broken skin, stop if irritation.
Why: balanced thirds, green-milky-woody arc, exact grams."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters -> {path}]")


if __name__ == "__main__":
    main()
