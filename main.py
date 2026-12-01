"""Bluetooth Toaster pitch entry.

Writes one pitch line to /output/entry.txt for make.fun's
The Useless Invention Pitch Tank bounty.

Deterministic: no wall clock, no randomness, no network, and no
files outside this repository. Every run writes the same bytes.
"""

import os

# The pitch is exactly 153 characters: inside the gate's 1-200 range.
# It is written with no trailing newline, so entry.txt holds the
# pitch alone and nothing else.
PITCH = "Investors, meet the Bluetooth Toaster: it toasts your bread from the next room, so every slice arrives cold, on schedule, with a firmware update pending."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
