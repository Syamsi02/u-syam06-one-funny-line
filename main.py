#!/usr/bin/env python3
"""One Funny Line — make.fun entry.

Writes a single original one-liner to /output/entry.txt.
Pure Python 3.13 standard library, no network, no dependencies.
"""

import os

LINE = (
    # Setup: a smart appliance messaging its owner at an odd hour.
    # Payoff: the leftovers are "emotionally unavailable" and the
    # toaster is the designated therapist. Personification twist.
    "My smart fridge texted me at 2 a.m. to say the leftovers were "
    "emotionally unavailable and I should talk to the toaster about it."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate is 1-200"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
