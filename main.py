"""Suede Papyrus Santal — a kitchen perfumery entry for make.fun.

Attempt 3 at the inspired-by Santal 33 brief. Attempt 1, "Dry
Cardamom Sandal", ranked 584 in round 1: dry spice over sandalwood,
with 8.45g of its 10.00g concentrate stacked in the base. Attempt 2,
"Broken Fig, Bare Wood", ranked 772 of 2187 in round 2 — worse,
because chasing difference took it off-profile into green fig leaf,
away from the warm sandalwood, creamy, slightly smoky, leathery
profile the brief asks for, and its poetic opening spent characters
the recipe needed.

So attempt 3 comes back to the true Santal 33 skeleton — cardamom,
iris, violet, ambroxan, sandalwood, cedar, leather, musk — and tries
to win the way a working perfumer's recipe card wins: every material
listed once, in one layer, at a dose a home perfumer can weigh;
layer subtotals that sum exactly to the 10.00g concentrate; dilution
maths that closes (10.00g + 40.00g ethanol = 50.00g at 20% EDP);
a staged mixing order with maceration time; and a safety note that
names the materials to check against IFRA limits before scaling.
Minimal poetry, nothing the blender has to guess.

Running this file prints the entry and writes it to entry.txt.
"""

import os

ENTRY = """Suede Papyrus Santal (inspired by Santal 33). Grams; 10.00g concentrate.
Top 1.20g: cardamom EO 0.35, bergamot FCF 0.25, violet leaf abs. 10% 0.10, Hedione 0.50.
Heart 2.90g: alpha-isomethyl ionone 0.55, Virginia cedarwood 0.60, cypriol EO 0.30, labdanum abs. 0.40, Suederal 0.35, Iso E Super 0.70.
Base 5.90g: Sandalore 1.70, Polysantol 0.90, Ambroxan 0.85, Habanolide 0.85, Cashmeran 0.30, benzyl salicylate 0.60, ethylene brassylate 0.70.
Check: 1.20+2.90+5.90=10.00g. Dilute 20% EDP: 10.00g concentrate + 40.00g perfumer's ethanol = 50.00g.
Method: dissolve Ambroxan/Cashmeran in ethanol first. Weigh base, heart, then top; rest sealed 48h. Add ethanol in a thin stream, stir 5 min. Macerate dark/cool 3 weeks, invert weekly; chill-filter if cloudy.
Safety: verify IFRA Cat.4 limits/allergens (cardamom, cypriol, labdanum, benzyl salicylate) before scaling; gloves, never neat. Patch-test finished EDP inner forearm 48h; external only, avoid eyes/broken skin, stop if irritation."""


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
