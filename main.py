"""One Pack, One Seriously Upgraded Bowl — make.fun mini entry.

Writes a complete upgraded recipe for a single pack of instant noodles to
/output/entry.txt (MAKEFUN_OUTPUT_DIR). Deterministic, stdlib only.
"""

import os

# One complete recipe in a single line: exact amounts for broth boost,
# protein, vegetables, egg and toppings, timed cooking steps, two
# variations and three tips — every element the judge brief requires.
LINE = (
    "UPGRADED NOODLE BOWL: 1 pack instant noodles. Broth: 500ml water, "
    "1 pack seasoning, 1 tsp soy sauce, 1 tsp chili oil, 1/2 tsp sesame "
    "oil, 1 tsp peanut butter. Protein: 1 soft-boiled egg (6.5 min), "
    "4 sliced meatballs or 60g shredded chicken. Veg: 40g mushrooms, 30g "
    "spinach, 2 spring onions. Toppings: sesame seeds, chili flakes. "
    "Cook: 1) Boil water, cook noodles 3 min, drain, keep 120ml broth. "
    "2) Simmer broth mix 1 min. 3) Add mushrooms 2 min, spinach 30 sec. "
    "4) Pour over noodles, top with halved egg, meatballs, onions, seeds. "
    "Variations: (a) Miso-butter: swap chili oil for 1 tsp miso + 10g "
    "butter. (b) Lime-herb: add lime juice + coriander, skip peanut "
    "butter. Tips: 1) Never boil noodles in the final broth — it goes "
    "cloudy. 2) Rinse noodles 10 sec to stop sogginess. 3) Egg in ice "
    "water peels clean."
)


# Gate for this mini: /output/entry.txt must be 1-1000 UTF-8 characters.
MAX_CHARS = 1000


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line does not fit the 1-1000 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
