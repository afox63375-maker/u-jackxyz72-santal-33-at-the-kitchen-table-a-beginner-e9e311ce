#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table - a beginner perfume recipe.

Writes one short recipe to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output). Standard library only, fully deterministic.
"""

import os

# (grams, label) for a 100 gram batch. The proportions keep the
# creamy sandalwood in front, with powdery iris and dry leather
# clearly readable, exactly as the brief asks.
INGREDIENTS = [
    (78.0, "perfumer's alcohol"),
    (9.0, "sandalwood oil"),
    (3.0, "cedarwood oil (cedar)"),
    (3.0, "ambroxan (ambrox) 10% in DPG"),
    (2.0, "iris butter 10% (orris)"),
    (1.5, "alpha-isomethyl ionone (violet)"),
    (1.5, "leather accord 10% (birch tar)"),
    (1.0, "cardamom oil"),
    (1.0, "cypriol oil (papyrus accord)"),
]

RECIPE = """Santal 33 at the Kitchen Table - Beginner Perfume (100 g batch)

Kit: dark glass bottle, 0.01 g scale, coffee filter.

Ingredients (grams):
78.0 perfumer's alcohol
9.0 sandalwood oil
3.0 cedarwood oil (cedar)
3.0 ambroxan (ambrox) 10% in DPG
2.0 iris butter 10% (orris)
1.5 alpha-isomethyl ionone (violet)
1.5 leather accord 10% (birch tar)
1.0 cardamom oil
1.0 cypriol oil (papyrus accord)
Total: 100.0 g - spicy cardamom opening, creamy sandalwood, powdery iris/violet, dry leather, cedar, papyrus.

Method:
1. Bottle on scale, tare, weigh concentrated oils and accords first.
2. Add alcohol slowly, cap, shake 1 minute until clear.
3. Macerate/cure 4 weeks in a cool dark cupboard; shake daily in week 1, then weekly.
4. Filter through coffee paper, rest 48 hours, bottle and label with date.

Safety: patch test a drop inside your elbow, wait 24 hours before wider use; stop if irritation occurs. Keep from flame, eyes, children; never on broken skin.
"""


def main() -> None:
    total = sum(grams for grams, _label in INGREDIENTS)
    assert abs(total - 100.0) < 1e-9, total
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    for note in (
        "sandalwood", "cardamom", "iris", "violet",
        "ambrox", "leather", "papyrus", "cedar",
    ):
        assert note in RECIPE.lower(), note
    assert "patch test" in RECIPE.lower()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
