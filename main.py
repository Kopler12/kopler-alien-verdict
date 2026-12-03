#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun bounty entry.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.
"""

import os

ENTRY = (
    "The shuttle runs on liquified dinosaurs that scream every time it "
    "starts, and the driver calls this 'character'. "
    "One star \u2014 I would not orbit again."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 250 characters,
    # not only white space, and at most two sentences.
    assert 1 <= len(text) <= 250, f"entry length {len(text)} outside 1-250"
    assert text.strip(), "entry must not be blank"
    assert text.count(".") <= 2, "entry must be at most two sentences"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
