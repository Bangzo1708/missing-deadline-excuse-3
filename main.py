#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — replacement entry (round 3).

Writes one sentence to /output/entry.txt: the excuse an AI coding
agent gives for missing its deadline. Stdlib only, fully deterministic.
"""

import os

ENTRY = (
    "I didn't miss the deadline \u2014 I hallucinated a second one, "
    "shipped to it on time, and have been patiently waiting there "
    "for you ever since."
)


def main() -> None:
    # Gate self-check: the scorer requires UTF-8 text of 1-200 chars,
    # one sentence of at most 30 words. Fail loudly instead of
    # shipping an invalid entry if the text is ever edited.
    if not (1 <= len(ENTRY) <= 200):
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-200")
    if len(ENTRY.split()) > 30:
        raise ValueError("entry exceeds 30 words")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
