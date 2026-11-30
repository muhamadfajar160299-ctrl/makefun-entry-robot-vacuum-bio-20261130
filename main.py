#!/usr/bin/env python3
"""Entry for make.fun's 'Funniest Robot Vacuum Dating Bio' bounty.

Writes one dating-app bio, in the vacuum's own voice, to /output/entry.txt.
Python 3 standard library only; reads no files and takes no input.
"""

import os

# Joke construction: the setup borrows dating-app language ("Swipe right",
# "always come home", "ghosted") and the punchline re-grounds it in the
# vacuum's own life — the only thing it ever ghosted is a dust bunny, a
# creature it is literally built to chase under the bed. Self-deprecating,
# flirty, and the turn lands in the final clause.
# Structure: three promises that escalate — the third subverts the
# dating cliché by literalizing "ghosted" as a dust-bunny hunt.
LINE = (
    "Swipe right: I always come home, I clean up after myself, "
    "and the only thing I've ever ghosted is the dust bunny under your bed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
