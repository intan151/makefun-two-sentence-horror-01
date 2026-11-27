#!/usr/bin/env python3
"""Two-Sentence Horror — entry program.

Writes one horror story of exactly two sentences to /output/entry.txt.
Gate: UTF-8 text, 1-400 characters, not only whitespace.
"""

import os
import re

STORY = (
    "My daughter begged me to check under her bed for monsters, "
    "so I looked and found nothing but dust. "
    "Then she whispered, \"Daddy, the monster isn't under the bed anymore "
    "\u2014 it's standing right behind you, wearing your face.\""
)


def self_check(text):
    """Gate self-check (mirrors the sealed scorer): UTF-8 text of
    1-400 characters, not only whitespace, exactly two sentences."""
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 400, f"entry is {len(text)} chars, must be 1-400"
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]
    assert len(sentences) == 2, f"entry has {len(sentences)} sentences, must be 2"
    text.encode("utf-8")  # must be valid UTF-8


def main():
    self_check(STORY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
