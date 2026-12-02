#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence - make.fun entry.

Writes a single-line product review of being an adult to /output/entry.txt.
One sentence, 21 words, plain text, no links, no line breaks.
"""
import os

ENTRY = "Adulthood is a subscription you never signed up for: the free trial ends at eighteen, and the bills arrive monthly forever."

def main():
    # The gate: 1-160 characters, at most 25 words, one line.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
