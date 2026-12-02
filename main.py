#!/usr/bin/env python3
"""Entry for make.fun competition "Where the GPS Finally Gives Up".

Writes the one line a GPS says out loud at the moment it finally gives
up on you to /output/entry.txt. Deterministic, stdlib only, no network,
no wall clock.
"""

import os

LINE = "You know what? I've been guessing since the second turn. You're on your own now."


def main() -> None:
    # Gate sanity check: the entry must be one line of 1-200 characters,
    # not only whitespace, so it passes the sealed scorer's gate.
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
