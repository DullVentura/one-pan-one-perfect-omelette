#!/usr/bin/env python3
"""Write the one-pan perfect omelette recipe to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.

v1 (5 Des 2026): Gruyere + ham base, Parmesan-crust + cloud-lift variations —
won the Local Rubric Duel 3/3 vs a strong baseline (R2 75-36, R3 90-41) and
3/3 vs candidates B and C on the judge brief's five criteria (see duel.py).
The 1 tbsp water is deliberate: it turns to steam in the pan and lifts the
eggs, which is what keeps the omelette fluffy without milk or cream.
"""
import os

TEXT = (
    "3 large eggs, 1 tbsp water, 1/4 tsp fine salt, pinch black pepper, "
    "15 g butter, 30 g grated Gruyere, 1 tbsp chives, 20 g ham.\n"
    "1. Whisk eggs, water, salt and pepper 20 seconds until pale gold, "
    "never foamy.\n"
    "2. Melt butter in a 20 cm pan over medium-low heat, 30 seconds, until "
    "foaming and nutty, not brown.\n"
    "3. Pour in eggs; stir 20 seconds, pulling set edges to the centre.\n"
    "4. When mostly set, top still glossy, about 60 seconds, scatter "
    "Gruyere, ham, half the chives over one half.\n"
    "5. Fold, slide onto a warm plate after 20 seconds, rest 30 seconds, "
    "middle creamy.\n"
    "VARIATIONS: (1) Parmesan crust: dust 1 tbsp Parmesan into the pan 10 "
    "seconds before the eggs; lacy golden shell. (2) Cloud lift: whip 1 egg "
    "white to soft peaks, fold into yolks; same pan, same time, twice the "
    "height.\n"
    "TIPS: (1) Off the heat while the top still shines; carry-over heat sets "
    "it. (2) Medium-low only; high heat turns eggs rubbery in seconds. "
    "(3) Whisk just until blended; overbeaten eggs turn tough and flat."
)


def main() -> None:
    # The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 1000
    # characters, not only white space. Refuse to write anything else.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise SystemExit(f"text is {len(TEXT)} characters, outside the 1-1000 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
