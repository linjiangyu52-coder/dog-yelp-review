"""A Dog's One-Line Yelp Review: the fridge.

A small program that outputs one short, funny Yelp review written by a
dog about an everyday object: the fridge. The review is fixed, so every
run prints exactly the same line, byte for byte.

Run it:

    python3 main.py

It prints the review and writes it to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set), after checking it
against the competition gate: one line of UTF-8 text, 1 to 200
characters, not only whitespace. It then reads the file back to prove
the stored entry is exactly the review it printed.
"""

import os
import sys

# The review: five stars for a fridge that never once opens for the dog.
# Dog logic all the way through (smells, snacks, waiting by the food),
# and the last clause is the punchline: hope is the only snack in reach.
REVIEW = (
    "Five stars for the fridge. It hums all day, smells like every good "
    "thing in the world, and opens for everyone but me. I sit in front "
    "of it anyway: hope is the only snack I can reach."
)


def check_review(line: str) -> None:
    """Guard the contract the competition grades: one line, 1-200 chars."""
    if "\n" in line or "\r" in line:
        raise ValueError("the review must be a single line")
    if not line.strip():
        raise ValueError("the review must not be only whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError("the review must be 1-200 characters long")
    if not line.endswith("."):
        raise ValueError("the review must end with a full stop")
    # The star rating is part of the joke, so the review must name it:
    # a Yelp review with no stars is not a Yelp review.
    if "stars" not in line.lower():
        raise ValueError("the review must name its star rating")


def verify_output(path: str) -> None:
    """Read the written entry back and prove it matches the review."""
    with open(path, encoding="utf-8") as handle:
        stored = handle.read().strip()
    if stored != REVIEW:
        raise ValueError("entry.txt does not match the printed review")


def main() -> int:
    check_review(REVIEW)
    print(REVIEW)
    print(f"({len(REVIEW)} characters, one line)", file=sys.stderr)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    verify_output(entry_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
