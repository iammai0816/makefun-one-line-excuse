#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny excuse for a game studio delaying its biggest game
yet again to /output/entry.txt (one line, at most 200 characters).
"""

import os

EXCUSE = (
    "The hero's horse ate the script, so until the horse tells us how the "
    "game ends, there is no game to ship."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
