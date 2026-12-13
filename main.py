#!/usr/bin/env python3
"""Game character's one-line Yelp review of the player who controls them.

Writes a single line (1-199 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Python stdlib only.
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 One star. My hero respawns into the same "
    "spike pit, dies, and blames the controller \u2014 47 deaths, zero "
    "lessons, and somehow it's MY fault."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
