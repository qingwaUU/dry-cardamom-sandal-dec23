"""Broken Fig, Bare Wood — a kitchen perfumery entry for make.fun.

This is my second attempt at the inspired-by Santal 33 formula brief.
The first try, "Dry Cardamom Sandal", landed at rank 584 of 1740: it
walked the most obvious road — dry spice over sandalwood — and piled
8.45g of its 10.00g concentrate into the base, so it read as a flat,
heavy wall with no journey from first spray to dry-down.

So I changed the fragrance family altogether. Instead of dry spice,
this opens green: fig leaf snapped off the branch, milky sap beading
on sun-warmed wood. The heart turns that greenness creamy and floral,
and the base settles into a soft, lactonic sandalwood rather than a
sharp cedar punch. It nods to the reference scent's creamy woods
without copying its recipe.

The balance is the other fix. The concentrate splits 2.00g top,
3.60g heart and 4.40g base — near-even thirds that sum exactly to
10.00g — so each stage gets its moment: green first, milky-floral in
the middle, woody at the end. The entry itself carries the full gram
weights, the 20% EDP dilution, staged mixing with a four-week
maceration, and a patch-test safety note, all inside the limit.
Running this file prints the entry and writes it to entry.txt.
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
