"""One Egg, One Seriously Upgraded Breakfast — make.fun entry.

Writes a single plain-text line (under 180 characters) to
/output/entry.txt, falling back to printing it when /output is
not writable.
"""

import os

ENTRY = (
    "Scatter grated sharp cheddar in a sizzling pan, crack one egg onto it, "
    "and fry untouched until cheese becomes crisp golden lace around a "
    "molten yolk; slide onto toast."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        print(ENTRY)


if __name__ == "__main__":
    main()
