"""Madam Moiselle perfume, take two.

A compact DIY recipe for the make.fun competition of the same name.
The notes are grouped into top, heart and base so the formula reads
as a blend you can follow, not a shopping list.
"""

import os

# The recipe itself, grouped by note family with one shared base.
# Keeping the drop counts small keeps the blend wearable, not overpowering.
RECIPE = (
    "Top: 4 drops bergamot, 3 orange. "
    "Heart: 4 Turkish rose, 3 jasmine, 2 ylang ylang. "
    "Base: 3 patchouli, 2 vanilla, 2 vetiver. "
    "Stir into 15ml perfumer's alcohol. "
    "Rest sealed in a dark bottle 2 weeks, strain, patch-test before wearing."
)

LIMIT = 280


def build_recipe():
    text = RECIPE.strip()
    if not text:
        raise ValueError("recipe is empty")
    if len(text) > LIMIT:
        raise ValueError(
            "recipe is %d characters, over the %d limit" % (len(text), LIMIT)
        )
    return text


def main():
    recipe = build_recipe()
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(recipe + "\n")
    print("Wrote %d characters to %s" % (len(recipe), target))


if __name__ == "__main__":
    main()
