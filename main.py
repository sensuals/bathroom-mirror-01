"""Bathroom Mirror Note.

Writes the single mirror note to /output/entry.txt: the scale's
batteries are hidden until after breakfast, so this morning
measures toast, not worth.
"""

import os

ENTRY = (
    "I hid the scale's batteries till after breakfast, love. "
    "This morning we measure toast, not worth."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
