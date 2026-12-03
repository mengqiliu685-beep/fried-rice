#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe entry.

Writes one complete fried rice recipe to /output/entry.txt.
No network, no secrets, no external files.
"""
import os
import sys
from pathlib import Path

RECIPE = (
    # Gate: 1-1000 chars of plain text.
    "Miso-Butter Fried Rice (serves 2). Rice: 400g cold day-old jasmine rice. "
    "Sauce: 1 tbsp white miso, 1 tbsp light soy, 1 tsp dark soy, 1 tsp Shaoxing wine, "
    "1 tsp sugar, 1/2 tsp white pepper. Protein: 150g diced lap cheong. "
    "Veg: 100g sweetcorn, 80g peas, 3 spring onions. Egg: 2 eggs. "
    "Aromatics: 3 garlic cloves, 1 tbsp ginger, 1 tbsp butter, 1 tsp chilli crisp.\n"
    "1. Whisk sauce; beat eggs with salt. 2. Wok hot, 1 tbsp oil, lap cheong 2 min until crisp, remove. "
    "3. Garlic and ginger 20 sec, egg in, scramble 30 sec, remove. "
    "4. Rice in, press flat, leave 90 sec to char, toss. "
    "5. Sauce over, toss 1 min; corn, peas, lap cheong, egg back, toss 1 min. "
    "6. Off heat, butter, spring onions, chilli crisp; toss until glossy.\n"
    "Variations: kimchi and gochujang instead of miso; or prawns and pineapple with lime zest.\n"
    "Tips: cold day-old rice, never fresh; wok smoking hot, cook in batches so grains fry, not steam; "
    "let rice sit to catch char, and add sauce to the wok edge so it caramelises, not soaks in."
)

def main() -> int:
    text = RECIPE.strip()
    if not (1 <= len(text) <= 1000):
        print(f"error: entry is {len(text)} chars, gate is 1-1000", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
