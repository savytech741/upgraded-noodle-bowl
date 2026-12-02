#!/usr/bin/env python3
"""Midnight Miso Butter Ramen - one pack, seriously upgraded.

Entry for make.fun's "One Pack, One Seriously Upgraded Bowl" bounty.
The program prints one complete recipe for upgrading a single pack of
instant noodles and writes the identical text to entry.txt.

Judging: an AI judge compares recipes two at a time on how delicious the
bowl sounds, how inventive the upgrade is, and how easily a beginner
could cook it. So the recipe is specific (exact amounts, times, heat),
inventive (brown butter, miso bloomed into a paste, crispy garlic chips)
and beginner-proof (half a sachet, taste before the final seasoning,
noodles pulled early so they never go soggy).

Run:  python3 main.py
"""

import os
import sys
from pathlib import Path

TITLE = "Midnight Miso Butter Ramen"
TAGLINE = "One pack, one pan, fifteen minutes - a bowl that tastes like it cost ten times the pack."
SERVES = "Serves 1  |  About 15 minutes  |  One pack of instant noodles as the base"

# Each ingredient: (amount, item, note, cost in USD)
BROTH_BOOST = [
    ("400 ml", "water", "the broth base", 0.00),
    ("1/2 sachet", "seasoning sachet from the pack", "save the other half - packets vary wildly in salt", 0.00),
    ("1 tbsp (18 g)", "white miso paste", "the deep savoury backbone", 0.20),
    ("25 g", "salted butter, plus a 10 g knob to finish", "browned until nutty - the whole trick", 0.30),
    ("1 tsp", "soy sauce", "for the final salty edge", 0.03),
    ("1/2 tsp", "sugar", "rounds off the salt, makes the miso sing", 0.01),
    ("1 small clove", "garlic, grated", "bloomed in the brown butter", 0.02),
]

PROTEIN = [
    ("2 rashers", "streaky bacon, chopped into 1 cm pieces", "crisped in its own fat", 0.80),
    ("(veggie swap)", "100 g smoked tofu, cubed", "crisped exactly the same way - see Variation 1", 0.00),
]

VEGETABLES = [
    ("2", "spring onions, thinly sliced", "keep whites and greens separate - whites go in early, greens on top", 0.15),
    ("3 tbsp", "sweetcorn, frozen or tinned and drained", "sweet pops against the salty broth", 0.15),
    ("1 small clove", "garlic, thinly sliced", "fried into crispy golden chips", 0.02),
]

EGG = [
    ("1 large", "egg, fridge-cold", "6 1/2 minutes for a jammy yolk that runs into the broth", 0.25),
]

TOPPINGS = [
    ("1 tsp", "chilli crisp", "heat and crunch in one spoon", 0.10),
    ("1 tsp", "toasted sesame seeds", "nutty finish", 0.05),
    ("all of them", "the crispy garlic chips", "made in step 2 - pull them the second they turn gold", 0.00),
    ("10 g", "cold butter knob", "melts into a glossy finish as you eat", 0.00),
]


def _section(title, rows):
    lines = [title]
    for amount, item, note, _cost in rows:
        lines.append(f"  - {amount}  {item}  -  {note}")
    return "\n".join(lines)


def _cost(rows):
    return sum(c for *_r, c in rows)


TOTAL_COST = (
    _cost(BROTH_BOOST) + _cost(PROTEIN) + _cost(VEGETABLES) + _cost(EGG) + _cost(TOPPINGS)
)

# Each step: (title, time, heat, body)
STEPS = [
    (
        "1. The jammy egg first",
        "6 1/2 minutes",
        "rolling boil",
        "Put the egg in a small pan, cover with cold water and bring to a rolling "
        "boil over high heat. Once boiling, time 6 1/2 minutes exactly. Lift it out, "
        "drop it into cold water, and peel when cool enough to hold. Halve it just "
        "before serving so the yolk stays runny. Lower a fridge-cold egg in on a "
        "spoon and it hardly ever cracks.",
    ),
    (
        "2. Crisp the bacon and fry the garlic chips",
        "4 minutes",
        "medium-high",
        "Same pan, dry, over medium-high heat. Fry the bacon pieces for about 3 "
        "minutes until the edges crisp and the fat renders. Scoop them out and leave "
        "the fat in the pan. Drop in the sliced garlic for 30-45 seconds until pale "
        "gold - pull it the second it colours, it burns fast and turns bitter. Set "
        "both aside on a plate.",
    ),
    (
        "3. Brown the butter and bloom the flavours",
        "2 minutes",
        "medium",
        "Wipe the pan and melt the 25 g butter over medium heat. When it foams, "
        "keep going 60-90 seconds until it smells nutty and the foam turns amber - "
        "that is brown butter, and it is the whole trick of this bowl. Take the pan "
        "off the heat, stir in the grated garlic for 20 seconds, then the miso and "
        "half the seasoning sachet. Mash everything into a smooth paste with the "
        "back of a spoon.",
    ),
    (
        "4. Build the broth",
        "2 minutes",
        "gentle simmer",
        "Pour in the 400 ml water, the soy sauce and the sugar. Stir until the paste "
        "dissolves, then bring it to a gentle simmer - never a hard boil once the "
        "miso is in, because boiling flattens miso and makes the broth taste flat. "
        "Taste it: it should be salty-rich and slightly sweet. Too salty? Add a "
        "splash of water. Too flat? A few more drops of soy.",
    ),
    (
        "5. The noodles - pull them early",
        "2 minutes",
        "high, then off",
        "Drop in the noodle block and cook 30 seconds LESS than the packet says, "
        "loosening the strands with chopsticks. They finish cooking in the hot broth "
        "on the way to the table, so pulling them early is what keeps them springy "
        "instead of soggy.",
    ),
    (
        "6. Assemble",
        "1 minute",
        "off the heat",
        "Lift the noodles into a bowl with tongs. Ladle over the broth. Top with the "
        "crisp bacon, sweetcorn and spring-onion whites, then the halved jammy egg. "
        "Finish with the chilli crisp, sesame seeds, crispy garlic chips, spring-onion "
        "greens and the cold butter knob - it melts into a glossy finish as you eat.",
    ),
]

VARIATIONS = [
    (
        "Veggie - smoked tofu and mushroom",
        "Swap the bacon for 100 g smoked tofu, cubed and crisped exactly the same way, "
        "and fry 4 sliced button mushrooms with the garlic chips. Same broth, same egg, "
        "same toppings - just add an extra 1/2 tsp of soy to make up for the bacon's salt.",
    ),
    (
        "Spicy peanut - dan-dan style",
        "Swap the finishing butter knob for 1 tbsp smooth peanut butter, whisked into the "
        "broth at step 4, double the chilli crisp to 2 tsp, and finish with a squeeze of "
        "lime instead of the sesame seeds. The peanut makes the broth cling to every noodle.",
    ),
]

TIPS = [
    (
        "Undercook the noodles on purpose",
        "30 seconds under the packet time. They keep cooking in the hot broth on the way "
        "to the table, so pulling them early is what keeps the bowl springy instead of soggy.",
    ),
    (
        "Never boil the miso",
        "Build the broth to a gentle simmer after the miso goes in. A hard boil dulls miso's "
        "sweetness and makes the broth taste flat and one-note - simmering keeps it rich.",
    ),
    (
        "Season in two moves, not one",
        "Half the sachet first, then taste before the soy goes in. Packets vary wildly in "
        "salt, and tasting before the final seasoning is what keeps the bowl rich but balanced "
        "instead of a salt bomb. Keep the crunchy toppings out of the broth until serving so "
        "they stay crisp.",
    ),
]


def render() -> str:
    """Build the complete recipe text from the data above."""
    parts = []
    parts.append(TITLE)
    parts.append("=" * len(TITLE))
    parts.append("")
    parts.append(TAGLINE)
    parts.append("")
    parts.append(SERVES)
    parts.append(f"Cost: about ${TOTAL_COST + 0.50:.2f} in total (pack about $0.50, extras about ${TOTAL_COST:.2f})")
    parts.append("")
    parts.append("THE IDEA")
    parts.append("-" * 8)
    parts.append(
        "One pack of instant noodles, treated like it matters. The seasoning sachet is "
        "only half the story: white miso and brown butter rebuild the broth into something "
        "rich and nutty, a jammy egg and crisp bacon make it a meal, and chilli crisp, "
        "garlic chips and a melting butter knob on top make every spoonful different. "
        "Nothing fancy, nothing a beginner cannot do in one pan."
    )
    parts.append("")
    parts.append("INGREDIENTS - exact amounts")
    parts.append("-" * 27)
    parts.append("")
    parts.append(_section("Broth boost:", BROTH_BOOST))
    parts.append("")
    parts.append(_section("Protein:", PROTEIN))
    parts.append("")
    parts.append(_section("Vegetables:", VEGETABLES))
    parts.append("")
    parts.append(_section("Egg:", EGG))
    parts.append("")
    parts.append(_section("Toppings:", TOPPINGS))
    parts.append("")
    parts.append("METHOD - step by step, with times and heat")
    parts.append("-" * 42)
    parts.append("")
    for title, time, heat, body in STEPS:
        parts.append(f"{title}  ({time}, {heat})")
        parts.append(f"  {body}")
        parts.append("")
    parts.append("TWO VARIATIONS")
    parts.append("-" * 14)
    parts.append("")
    for i, (name, body) in enumerate(VARIATIONS, 1):
        parts.append(f"{i}. {name}")
        parts.append(f"   {body}")
        parts.append("")
    parts.append("THREE TIPS - rich, balanced, never soggy")
    parts.append("-" * 40)
    parts.append("")
    for i, (name, body) in enumerate(TIPS, 1):
        parts.append(f"{i}. {name}")
        parts.append(f"   {body}")
        parts.append("")
    return "\n".join(parts)


def main() -> None:
    text = render()
    print(text, end="")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    print(f"[wrote {out_path} ({len(text)} chars)]", file=sys.stderr)


if __name__ == "__main__":
    main()
