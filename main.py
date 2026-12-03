#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- the melting face -- to /output/entry.txt.
The wallet today: melting. No words, no letters, no numbers, nothing
but the single emoji, with no trailing newline.
"""

import os

EMOJI = "\U0001fae0"  # 🫠 MELTING FACE

# Deterministic: the output is a single fixed emoji, identical on every run.

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
