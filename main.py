#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to
/output/entry.txt: a single line of plain text, at most 25 words,
funny and painfully accurate.

The label leans on the most recognisable human contradiction of all:
we print instructions for a creature whose defining trait is ignoring
instructions while insisting everything is fine.
"""

# The label itself. One line, one sentence after the WARNING header,
# 23 words, well inside the 180-character gate.
LABEL = (
    "WARNING: Contains one human. Runs on caffeine and compliments, "
    "ignores all instructions including this one, and insists it is "
    "fine while falling apart."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("label is empty")
    if "\n" in text.strip():
        raise ValueError("label must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"label is {len(text)} chars, over {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"label is {len(words)} words, over {MAX_WORDS}")


def main() -> None:
    """Validate the label and write it to /output/entry.txt."""
    import os

    validate(LABEL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LABEL + "\n")
    print(f"wrote {len(LABEL)} chars, {len(LABEL.split())} words -> {out_path}")


if __name__ == "__main__":
    main()
