#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single fictional memecoin pitch -- one sentence, no real coin,
no contract, no purchase -- to /output/entry.txt.

The pitch: DUSTBUNNY, a made-up memecoin that grows quietly under your
bed while your other coins are out making noise. The name and the line
need each other: dust bunnies live under beds, they gather quietly, and
the coin takes itself completely seriously about it.
"""

import os

ENTRY = (
    "DUSTBUNNY: the memecoin that grows quietly under your bed "
    "while your other coins are out making noise."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
