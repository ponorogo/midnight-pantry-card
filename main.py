#!/usr/bin/env python3
"""Write the Midnight Pantry Rescue recipe card deterministically."""

import os
from pathlib import Path

CARD = """ANCHOVY-GARLIC SPAGHETTI, WHITE BEANS & CHILI CRUMBS
Serves 1; 12 minutes.
Pantry: 90g spaghetti; 50g tin anchovies, oil and all; 120g drained cannellini beans; 25g breadcrumbs; 2 sliced garlic cloves; 1/2-1 tsp chili flakes; 30ml olive oil; 1 tsp red-wine vinegar; pepper; salt.
1. Boil pasta in 1L water with 8g salt; reserve 150ml pasta water.
2. Toast crumbs in 10ml oil 2-3 min until deep gold; tip out.
3. When pasta has 4 min left, low heat: remaining 20ml oil, anchovies, garlic, chili. Mash 90 sec until anchovies melt; garlic pale gold, not brown.
4. Add beans and 60ml pasta water; simmer 2 min, crush 1/3 beans for cream.
5. Drain pasta 1 min early; toss in pan 60-90 sec, adding pasta water by tbsp till glossy, clinging, no puddle.
6. Off heat: vinegar, lots of pepper; taste, then salt. Crumbs on at table, to stay crisp.
Pro tip: Flat? Add vinegar 1/2 tsp at a time, not salt—acid wakes anchovy and beans without harshness.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
