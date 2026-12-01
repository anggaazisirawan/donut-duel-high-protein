#!/usr/bin/env python3
"""Write one high-protein donut recipe (1 kg of flour) to entry.txt."""
import os
from pathlib import Path

TITLE = "1 kg HIGH-PROTEIN DONUTS (24)"
DOUGH = "1000 g high-protein bread flour (13%), 480 g cold milk, 120 g sugar, 4 eggs (200 g), 80 g soft butter, 30 g fresh yeast (10 g instant), 18 g salt. Strong flour drinks water: hold back 30 g milk."
STEPS = (
    "1. Foam yeast in 100 g milk + 1 tsp sugar, 10 min.",
    "2. Mix flour, salt, sugar; add milk, eggs, yeast. Knead 5 min slow, 8 min medium. Add butter in 3 goes, 6 min more until window-pane; dough 26C.",
    "3. Bulk 45 min at 26C, fold, chill 12-16 h at 4C.",
    "4. 55 g balls, rest 10 min, punch the hole, stretch to 9 cm. Proof 45 min at 28C/75% until a fingerprint springs back.",
    "5. Fry at 180C, 45 sec a side, flip once, drain on a rack.",
)
TOPPINGS = (
    "Glaze A: 200 g icing sugar, 40 g milk, 1/2 vanilla pod, pinch salt.",
    "Glaze B: 150 g 70% chocolate + 30 g butter at 45C, dip once.",
)
TIPS = (
    "Tips: 1) Hold oil at 180C, flip once: cooler soaks, hotter burns.",
    "2) Chill overnight: it relaxes strong gluten, so they rise full and stay soft.",
    "3) Drain on a rack, glaze barely warm, never cover hot.",
)


def build_recipe() -> str:
    blocks = (TITLE, DOUGH) + STEPS + TOPPINGS + TIPS
    return "\n".join(blocks)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    text = build_recipe().strip()
    # The gate takes 1 to 1000 characters of UTF-8 text.
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} characters, the gate allows 1 to 1000")
    target.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
