"""One-sentence Moon restaurant review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt. Pure standard library; no network, no files read.
"""

import os

REVIEW = (
    "The Moon earns four stars for a grey dining room with no menu, "
    "no waiter and no air, where the cheese \u2014 cold, imaginary, "
    "the best thing I never ate \u2014 almost justifies the $250,000 "
    "cover, so book the window seat and bring your own oxygen."
)


OUTPUT_PATH = os.path.join("/output", "entry.txt")
MAX_CHARS = 240


def main():
    if not 1 <= len(REVIEW) <= MAX_CHARS:
        raise ValueError("review must be 1-240 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
