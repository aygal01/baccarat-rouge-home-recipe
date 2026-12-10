#!/usr/bin/env python3
"""Write an original inspired-by Baccarat Rouge 540 home recipe.

The grader contract is one UTF-8 text of 1 to 1000 characters at
/output/entry.txt. Locally, when /output does not exist, the same text
is printed so the recipe can be checked without special setup.
"""

import os

RECIPE = """Ruby 540, original inspired-by blend (not the formula). 10 ml, ~18%.
Materials (perfumery suppliers): ambroxan 10% in DPG, amberwood accord, ambergris accord, saffron accord, jasmine absolute 10%, fir balsam 10%, cedarwood, oakmoss 10% (atranol-free/IFRA-compliant), ethyl maltol 10% (sugar-cane sweetness), perfumer's alcohol, amber spray bottle.
Concentrate 1.8 ml: ambroxan sol. .55, amberwood .45, ambergris .25, saffron .15, jasmine .12, ethyl maltol sol. .10, fir .08, cedar .07, oakmoss .03 (11/9/5/3/2/2/2/1/1 drops).
In glass, base-heart-top: ambroxan, oakmoss, cedar, fir, ethyl maltol, amber accords; jasmine+saffron last. Swirl; add alcohol to 10 ml (~8.2 ml). Cap, shake, macerate dark/cool 3-4 weeks (shake daily week 1), rest 2 days, test; adjust sweetness/saffron 1 drop after.
Wear 2-3 sprays on pulse points; don't rub. Store upright/dark/cool. Patch-test 24 h; stop if irritated. Keep oakmoss/jasmine low, check IFRA limits. Flammable: away from flame/eyes/children/broken skin."""


def main() -> None:
    """Write the recipe to the grader path, or print it locally."""
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, len(text)
    output_dir = "/output"
    if os.path.isdir(output_dir):
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text + "\n")
    else:
        print(text)


if __name__ == "__main__":
    main()
