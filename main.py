#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single-line excuse for being late to work to /output/entry.txt
(falling back to a local output/entry.txt if /output is not writable).

Gate (from competition.yaml): entry.txt must be UTF-8 text of 1 to 159
characters, not only white space.
"""

import os
import sys

ENTRY = (
    "My phone's face unlock didn't recognise me before coffee, "
    "so legally I didn't exist until 9:15."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, must be 1-159"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"

    candidates = ["/output/entry.txt", os.path.join(os.path.dirname(__file__), "output", "entry.txt")]
    written = None
    last_error = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            written = path
            break
        except OSError as exc:
            last_error = exc
    if written is None:
        raise RuntimeError(f"could not write entry.txt: {last_error}")

    print(text)
    print(f"chars={len(text)} bytes={len(text.encode('utf-8'))} -> {written}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
