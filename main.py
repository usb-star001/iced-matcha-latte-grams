"""Iced Matcha Latte in Grams - entry program (program/v1).

Writes one short DIY iced matcha latte recipe to /output/entry.txt.
Deterministic: same bytes on every run, no network, no input.
"""

# Revision after v1 run: numbered making order (clearer whisk -> layer sequence),
# a visible doneness cue (pale foam), and exact ratio arithmetic (4g to 210g
# water+milk) replacing the loose 1:60 melt claim, which fails strict melt math.
TEXT = (
    "Iced Matcha Latte, 1 glass. 1) Sift 4g ceremonial matcha into a bowl; "
    "add 60g water at 75C (1:15) and 10g honey, whisk fast W strokes 30 "
    "seconds until pale foam covers it, no lumps. 2) Fill a tall glass with "
    "120g ice and 150g cold whole milk. 3) Pour the matcha slowly over the "
    "back of a spoon so it sits in a green layer; stir before drinking. 4g "
    "matcha to 210g water and milk stays vivid as the ice melts. Tip: keep "
    "water at 75C; above 80C matcha turns bitter, at 75C it stays sweet and bright."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
