"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (597 characters, inside the 1-600 gate) to
/output/entry.txt. The recipe arithmetic in the pitch is exact:
360 + 110 + 170 + 30 + 200 + 90 + 40 = 1,000 g, and the protein
subtotals 53 + 57 + 62 + 6 = 178 g.
"""

import os
from pathlib import Path

# Opening hook: the whole pitch stays on the 1 kg high-protein pizza.
opening = "Tonight: 1 kg. 178g protein. Still pizza. "

# Crust: bread flour plus vital wheat gluten carries the dough to
# 53g protein (180g flour at ~13% + 40g gluten at ~75%) at a
# believable 59% hydration (130g water over 220g flour blend).
crust = (
    "Dough 360g (180g bread flour + 40g vital wheat gluten + "
    "130g water + 10g yeast, salt, oil) = 53g protein, "
    "blistered, chewy. "
)

# Sauce and cheese: cottage cheese blended into the tomato sauce
# adds protein without a watery base; mozzarella and parmesan
# bring the group to 57g (about 5 + 41 + 11).
sauce_and_cheese = (
    "Tomato-cottage sauce 110g + mozzarella 170g + "
    "parmesan 30g = 57g, bubbling, pulling, salty-edged. "
)

# Topping: shop-bought cooked chicken keeps the recipe practical
# for a first-timer and carries the largest protein share, 62g
# (200g at about 31%).
topping = "Shop-bought smoky paprika chicken 200g = 62g. "

# Finish: vegetables and the cool yogurt drizzle close the mass
# balance at exactly 1,000g and add the last 6g of protein.
finish = (
    "Charred peppers, onion, mushrooms 90g + cool garlic "
    "yogurt drizzle 40g = 6g. Total 1,000g. "
)

# Method: ordinary home-oven steps a first-timer can follow,
# ending on the per-quarter payoff (44g protein, ~475 kcal).
method = (
    "Knead 5 min, rise 1h, stretch on parchment, top, bake "
    "12-14 min at 250-275°C on a preheated tray. "
    "Rest, drizzle, quarter it: 44g protein, ~475 kcal each. "
    "A lifter's dinner, everyone's pizza night."
)

ENTRY = opening + crust + sauce_and_cheese + topping + finish + method


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
