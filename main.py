#!/usr/bin/env python3
"""Useless Invention Pitch Tank entry: the Autocorrect Pen.

Writes a single one-line pitch (200 characters or fewer) selling a
completely useless everyday invention to /output/entry.txt.
Deterministic: the same line every run, byte for byte.

The joke, for the record: a pen is an everyday object whose one job is
to make your thoughts readable later. The Autocorrect Pen does the
opposite of that job with total confidence -- it "corrects" your
handwriting into a font nobody can read, not even you. The pitch then
follows the absurdity through to its deadpan payoff: the one thing
this catastrophic failure is genuinely good for is keeping secrets,
because a note nobody can read is, technically, perfectly secure.
The straight face is the salesmanship: it is pitched to investors as
a security feature, not admitted as a defect. That is the whole
invention -- a privacy product that protects your notes from their
own author.
"""

import os

PITCH = (
    "Investors, meet the Autocorrect Pen: it rewrites your handwritten "
    "notes in a font nobody can read \u2014 including you \u2014 so your "
    "secrets stay safe forever, even from you."
)

MAX_CHARS = 200


def main() -> None:
    # Gate: the entry must be one non-blank line of 1-200 characters.
    if not PITCH.strip():
        raise ValueError("pitch must not be blank")
    if "\n" in PITCH:
        raise ValueError("pitch must be a single line")
    if len(PITCH) > MAX_CHARS:
        raise ValueError(
            f"pitch is {len(PITCH)} chars, over the {MAX_CHARS} limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
