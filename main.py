#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake (fresh build).

Writes one complete classic banana cake recipe built on one pound each of
flour, butter, sugar, eggs and very ripe bananas, with every amount repeated
in grams, to /output/entry.txt. Standard library only; fully deterministic.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE

Oven 180C (350F); butter and line a 9x5in loaf tin.

1 lb (454g) each: plain flour, soft butter, caster sugar, eggs (about 9), very ripe bananas, mashed (about 4). Plus 1 tsp baking powder, pinch of salt.

Cream butter and sugar 5 min till pale. Beat in eggs one by one, then bananas. Sift in flour, baking powder, salt; fold till just combined. Tip into tin.

Bake 55-65 min till deep gold and springy; a skewer comes out clean. Rest 10 min, then lift out.

Warm buttery crumb, soft banana sweetness, toasty caramelised crust.

VARIATIONS: 1) Fold in 150g dark chocolate chunks and chopped pecans. 2) Swap caster sugar for dark brown sugar, add 2 tsp mixed spice, for a sticky gingerbread note.

TIPS: Moist crumb - bananas black all over; stop folding once flour vanishes. Even rise - everything at room temperature, middle shelf, door shut 40 min. Banana flavour - mash bananas near-liquid; a pinch of salt lifts the taste."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
        f.write("\n")


if __name__ == "__main__":
    main()
