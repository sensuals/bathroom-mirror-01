"""Bathroom Mirror Note.

Writes the single mirror note to /output/entry.txt: a six-year-old
boss puts Dad's toothbrush in timeout for snoring, keeps the
dinosaur cup, and saves him the warm towel anyway.
"""

import os

ENTRY = (
    "Dad — your toothbrush is in timeout for snoring. "
    "Mine's in the dinosaur cup. "
    "I saved you the warm towel anyway. — Boss, age 6"
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-140 chars, not blank."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-140")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    line = check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
