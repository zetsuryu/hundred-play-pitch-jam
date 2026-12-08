#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam - entry #1.

Writes a single original game pitch (exactly four labeled lines)
to /output/entry.txt. Deterministic: no randomness, no network,
no reads of files outside this repository.
"""

from pathlib import Path

PITCH = (
    "Name: Lanternkeep\n"
    "Hook: You are the last keeper of a lighthouse whose beam bends time - "
    "every night, 17 ships from three different centuries appear, and you "
    "must guide exactly the right three home.\n"
    "Core loop: Read each ship's lantern signal, match it to the correct "
    "page in your 40-page codebook, then swing the beam inside a 3-second "
    "window; one wrong flash strands the ship, and the sea swaps in a "
    "stranger ship before dawn.\n"
    "Why replay: The codebook shuffles its pages every dawn, the tide "
    "hides two new shipwrecks per run, and every ten rescues unlocks a new "
    "century's fleet with ships you have never seen.\n"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
