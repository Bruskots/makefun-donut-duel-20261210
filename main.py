#!/usr/bin/env python3
"""Donut Duel entry: writes a classic glazed ring donut recipe to /output/entry.txt."""

import os

RECIPE = """Classic Glazed Ring Donuts - makes 12, ready in about 2 hours.

DOUGH: 300g plain flour (2 1/2 cups), 7g instant yeast (2 1/4 tsp), 40g caster sugar, 1/2 tsp salt, 120ml warm milk (40C), 1 large egg, 30g soft butter, 1 tsp vanilla extract.
GLAZE: 120g icing sugar, 2 tbsp milk, 1/2 tsp vanilla extract.

1. Stir flour, yeast, sugar and salt in a bowl. Add milk, egg and vanilla; mix to a shaggy dough, then knead 8 minutes until smooth and elastic. Knead in the butter, 2 minutes more.
2. Cover and rise 1 hour in a warm spot (about 25C) until doubled in size.
3. Roll dough 1cm thick. Cut 12 rings with an 8cm cutter and a 3cm hole cutter; re-roll scraps once. Rest 30 minutes until puffy.
4. Heat oil to 175C in a deep pan. Fry 3 at a time, 60-75 seconds per side, until deep golden. Drain on paper towel.
5. Whisk glaze ingredients until smooth. Dip the top of each warm donut, let set 10 minutes, and eat the same day."""


def main() -> None:
    # Gate: the entry must be 1-1000 UTF-8 characters (see kit RULES.txt).
    assert 1 <= len(RECIPE) <= 1000, f"recipe length {len(RECIPE)} outside 1-1000 gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
