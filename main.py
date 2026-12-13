#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt.

Stdlib only. The review is a single sentence of at most 25 words that
closes with a star rating, and fits the 1-180 character gate.
"""

import os
import shutil

REVIEW = (
    "Docking three stars: my knees creak like haunted stairs, my stomach "
    "heckles every quiet meeting, and one sneeze uninstalls my vision: "
    "★★☆☆☆"
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> None:
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # Revision after first uid-65534 test: guard the judge-facing shape too,
    # so a future edit cannot silently break the single-sentence/rating rule.
    if any(mark in text for mark in ".!?"):
        raise ValueError("entry must be one sentence with no full stops")
    rating = text.rsplit(" ", 1)[-1]
    if len(rating) != 5 or set(rating) - {"★", "☆"} or "★" not in rating:
        raise ValueError("entry must close with a 1-5 star rating")


def clean_output_dir(path: str) -> None:
    """Remove only the CONTENTS of the output directory, never the dir."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def main() -> None:
    validate(REVIEW)
    clean_output_dir(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as fh:
        fh.write(REVIEW)  # exact line, no trailing newline


if __name__ == "__main__":
    main()
