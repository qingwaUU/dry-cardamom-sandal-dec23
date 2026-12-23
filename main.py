"""Dry Cardamom Sandal — make.fun bounty entry.

Writes the exact entry text to /output/entry.txt, falling back to
output/entry.txt when /output is not writable, and prints it with
its character count.
"""

import os

ENTRY = """Dry Cardamom Sandal (inspired by Santal 33, not a clone) - 10.00g concentrate
Top 0.60g: cardamom EO 0.35, bergamot FCF 0.15, pink pepper EO 0.10.
Heart 0.95g: methyl ionone (iris) 0.55, violet leaf absolute 0.15, Hedione 0.25.
Base 8.45g: Sandalore 2.40, Iso E Super 2.20, Ambroxan 1.20, Virginia cedarwood EO 0.70, papyrus EO 0.45, Suederal (leather) 0.50, Cashmeran 0.35, labdanum 0.65.
Dilute to 20% EDP: 10.00g concentrate + 40.00g perfumer's ethanol.
Method: dissolve Ambroxan in a little ethanol first, rest 48h; add base, rest 24h; add heart, then top and remaining ethanol. Macerate sealed, dark and cool 3-4 weeks, inverting weekly; chill-filter if cloudy.
Safety: patch-test the diluted perfume on inner arm 24h before wearing; external use only, avoid broken skin/eyes, stop if irritation. Check current IFRA and supplier limits for every material.
Why: precise grams summing to 10.00g, staged maceration, honest inspired-by, safety."""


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
