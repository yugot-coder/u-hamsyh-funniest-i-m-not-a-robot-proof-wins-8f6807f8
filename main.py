#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes a single sentence (at most 25 words, 1-250 characters) proving its
writer is a human, not a robot, to /output/entry.txt.
Standard library only; deterministic output.
"""

import os

TEXT = (
    "I typed my password wrong three times, clicked 'forgot password', "
    "and reset it to the exact same password."
)

# Gate assertions: 1-250 characters, at most 25 words, one sentence.
assert 1 <= len(TEXT) <= 250, f"text length {len(TEXT)} outside 1-250"
assert len(TEXT.split()) <= 25, f"word count {len(TEXT.split())} over 25"
assert TEXT.count(".") == 1 and TEXT.endswith("."), "must be one sentence"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
