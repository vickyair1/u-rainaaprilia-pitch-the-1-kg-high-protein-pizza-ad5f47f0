"""Pitch the 1 kg High-Protein Pizza.

One short pitch, assembled in serving order: the hook, the crust,
the sauce and cheese, the chicken, the finish, and the method with
its per-quarter payoff. The arithmetic is exact and load-bearing:
360 + 110 + 170 + 30 + 200 + 90 + 40 = 1,000 g of pizza, and the
protein subtotals 53 + 57 + 62 + 6 = 178 g.
"""

import os
from pathlib import Path

# The hook states the whole case in three beats: weight, protein,
# and the promise that none of it stops being pizza.
HOOK = "Tonight: 1 kg. 178g protein. Still pizza. "

# Crust: vital wheat gluten lifts the dough to 53g protein
# (180g flour near 13% plus 40g gluten near 75%) at 59% hydration.
CRUST = (
    "Dough 360g (180g bread flour + 40g vital wheat gluten + "
    "130g water + 10g yeast, salt, oil) = 53g protein, "
    "leopard-blistered, chewy. "
)

# Sauce and cheese: cottage cheese blended into the tomato base
# adds protein without watering the crumb; with mozzarella and
# parmesan the group reaches 57g.
SAUCE_CHEESE = (
    "Tomato-cottage sauce 110g + mozzarella 170g + "
    "parmesan 30g = 57g, bubbling, pulling, salty-edged. "
)

# Chicken carries the largest single share, 62g from 200g, and its
# charred edges are the bite the cheese pull leads into.
CHICKEN = "Smoky paprika chicken 200g = 62g, edge-charred. "

# Finish: charred vegetables and the cool yogurt drizzle close the
# mass balance at exactly 1,000g and add the last 6g of protein.
FINISH = (
    "Charred peppers, onion, mushrooms 90g + cool garlic "
    "yogurt drizzle 40g = 6g. Total 1,000g. "
)

# Method: a home-oven routine a first-timer can follow, ending on
# the payoff per quarter and the reason to bake it tonight.
METHOD = (
    "Knead 5 min, rise 1h, stretch, top, bake 12-14 min at "
    "250-275°C on a hot tray. Drizzle, quarters: 44g protein, "
    "~475 kcal each. A lifter's dinner, everyone's pizza night. "
    "No shake required."
)

ENTRY = HOOK + CRUST + SAUCE_CHEESE + CHICKEN + FINISH + METHOD


def check_gate(text: str) -> None:
    """Fail loudly if the pitch would miss the sealed gate.

    The gate accepts 1 to 600 characters. The pitch's case rests on
    its arithmetic, so the totals a judge can verify — 1,000g and
    178g protein — must survive any edit.
    """
    if not 1 <= len(text) <= 600:
        raise ValueError(f"pitch length {len(text)} outside 1..600")
    if not text.strip():
        raise ValueError("pitch must not be only white space")
    for token in ("1,000g", "178g protein", "53g protein", "62g"):
        if token not in text:
            raise ValueError(f"pitch lost its {token} figure")


def main() -> None:
    check_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
