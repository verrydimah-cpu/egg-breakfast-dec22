"""One Egg, One Seriously Upgraded Breakfast — make.fun entry.

Writes a single plain-text line (under 180 characters) to
/output/entry.txt, falling back to printing it when /output is
not writable.
"""

import os

ENTRY = (
    "Scatter sharp cheddar in a hot nonstick pan, crack one egg over it, "
    "cover briefly, then fry until cheese becomes crackly golden lace "
    "around a jammy yolk; slide onto garlic toast."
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
