"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt (the grader's
MAKEFUN_OUTPUT_DIR). The recipe is fixed, deterministic text: one thick
slice of white bread plus exactly four ordinary pantry staples, with
quantities and ordered steps a first-time cook can follow in five minutes.
No network, no randomness, no clock, no input files.
"""

import os
import stat
import sys

RECIPE = """Midnight Salted Honey-Butter Toast

One thick slice of white bread, plus four pantry staples: 1 tbsp butter, 1 tbsp honey, a pinch of cinnamon, a pinch of flaky sea salt.

Melt the butter in a pan over medium heat until it foams and smells nutty. Fry the bread in it, 2 minutes a side, until deep golden and crisp at the edges. Lift onto a plate, drizzle the honey over it, dust with cinnamon, finish with the salt.

The salt makes the honey taste almost like caramel; the cinnamon warms it through. Crunchy, buttery, sweet-salty, gone in four bites, made in five minutes.
"""

# The gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters.
MAX_CHARS = 600


def main() -> int:
    text = RECIPE
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"recipe is {len(text)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("recipe is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
