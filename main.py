#!/usr/bin/env python3
"""Two-Sentence Horror — make.fun entry.

Writes one horror story of exactly two sentences (<=400 characters)
to /output/entry.txt. Deterministic, no network, no input.
"""

import os

# Gate from the competition rules: /output/entry.txt must be UTF-8 text
# of 1 to 400 characters, not only white space, in exactly two sentences.
MAX_CHARS = 400

ENTRY = (
    "The hospice nurse told me my grandmother's final words were "
    "'thank you for staying,' and I have replayed the recording a "
    "hundred times to be sure. I have never once been to her room, "
    "and the voice on the recording is mine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: the written entry must be exactly the entry text.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= MAX_CHARS, "entry must be 1-400 characters"
    assert written.strip(), "entry must not be only whitespace"
    assert written.count(".") == 2, "entry must be exactly two sentences"


if __name__ == "__main__":
    main()
