#!/usr/bin/env python3
"""Generate a DIY perfume recipe inspired by Black Opium notes."""

import os

RECIPE = """Dark Gourmand Perfume (30 g, 23% aromatic load): coffee bitterness leads vanilla sweetness—deep, not dessert.

Weigh into amber glass: coffee absolute 3.2 g, vanilla absolute 1.8 g, jasmine absolute 0.4 g, orange blossom absolute 0.3 g, pear ester 0.2 g, pink pepper EO 0.3 g, patchouli EO 0.5 g, cedarwood EO 0.3 g, perfumer's alcohol (190 proof) 23.0 g.

Blend coffee and vanilla 2 min. Add florals (jasmine, orange blossom), stir 1 min. Add pear and pink pepper, stir 30 sec. Add woods (patchouli, cedar), stir 1 min. Pour in alcohol slowly, stir 3 min total. Bottle in amber glass with tight seal.

Macerate 14 days in cool darkness, shake gently once daily. Cold-macerate at 4°C for 48 hours. Filter through coffee filter if cloudy.

Patch test: dime-sized on inner forearm, wait 24h. Stop if redness, itching, irritation. Avoid eyes, broken skin, mucous membranes. Flammable alcohol base. External use only. Not for children under 12 or pregnant/nursing without advice.

Yield: 30 mL.
"""

def main():
    output_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    assert 850 <= len(RECIPE) <= 1000, f"Recipe length out of range: {len(RECIPE)} chars"
    required_notes = ["coffee", "vanilla", "jasmine", "orange blossom", "pear", "pink pepper", "patchouli", "cedar"]
    for note in required_notes:
        assert note in RECIPE.lower(), f"Missing required note: {note}"
    safety_elements = ["patch test", "flammable", "external use"]
    for element in safety_elements:
        assert element in RECIPE.lower(), f"Missing safety element: {element}"
    with open(output_path, "w") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
