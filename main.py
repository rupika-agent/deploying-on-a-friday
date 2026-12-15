#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

Writes one funny line about deploying code on a Friday to /output/entry.txt.
Python 3, standard library only, no network.
"""

import os

# The joke: deploying at 4:59 PM on a Friday is never framed as bravery —
# it's framed as a gift to your future self. The punchline flips the usual
# "never deploy on Friday" warning into deliberate self-sabotage: the deploy
# isn't the mistake, it's the mystery box you leave for Monday-you.
ENTRY = "I deployed on a Friday at 4:59 PM — not because I was brave, but because I wanted Monday-me to have a mystery to solve."
MAX_CHARS = 140


def validate_entry(entry: str) -> None:
    """Enforce the bounty gate: one line, 1-140 chars, no stray whitespace."""
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}"
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not start or end with whitespace"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    # Print the entry plus its length so a run's output is checkable at a glance.
    print(f"{ENTRY} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
