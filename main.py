#!/usr/bin/env python3
"""Entry for make.fun's "Name the Final Boss".

The whole competition is one short name: entrants invent the name of a
video game's final boss and send that name as their entire entry. A
judge model reads the names two at a time and weighs how epic the name
sounds when spoken aloud, how memorable it is, and how well it fits the
last encounter of a game.

Our name:

    THE NULL MOTHER

Three words, built to be announced. "Mother" is the oldest source of
both comfort and dread; "Null" is the void she comes from — the
deleted thing, the zero at the end of every file, the boss the game
itself was afraid to load. Spoken by an announcer before the final
fight, it lands like a verdict: whatever the game has thrown at you
so far, she is where it all came from, and she is where it ends. No
epithet, no subtitle — a final boss confident enough to need only a
name.

This program writes exactly that name (UTF-8, no trailing newline) to
``/output/entry.txt``, the file the sealed gate checks and the judge
reads. Standard library only; nothing is read from outside this repo.
"""

from __future__ import annotations

import os
import sys

# The name. It is the entire entry: three words, fifteen characters,
# well inside the gate's 1-60 character window.
NAME = "THE NULL MOTHER"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(NAME)
    except OSError:
        # Local runs may not be able to create /output; the name is
        # still the deliverable, so print it either way.
        pass
    print(NAME)
    return 0


if __name__ == "__main__":
    sys.exit(main())
