"""One Line From a Houseplant That Has Given Up — the plant speaks.

Joke choice: the plant is not dramatic, just quietly done. The grievance is
specific to a houseplant — watering that depends on the owner remembering —
and the resignation is in the flat acceptance of the windowsill, as if a
sunny ledge were supposed to count as a whole life. Warm, specific, and
clearly the plant's voice rather than a generic complaint.

Revision: the first draft ("You water me when you remember, so I've stopped
pretending this windowsill is a life") stated the resignation too plainly.
Sharpened it with the panic-watering ritual, the owner praising a brown leaf
as "resilience", and the quiet formal resignation from the windowsill — the
quiet part said out loud, with a specific leaf to prove it.
"""

import os

LINE = "Fine, water me in a panic every Sunday and call this brown leaf 'resilience' — I've quietly resigned from this windowsill."
MAX_CHARS = 160


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    with open(path, "r", encoding="utf-8") as f:
        read_back = f.read()

    assert read_back == LINE + "\n", "round-trip mismatch"
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert LINE.strip(), "must be non-blank"
    assert 1 <= len(LINE) <= MAX_CHARS, f"out of 1-{MAX_CHARS} chars: {len(LINE)}"
    assert LINE[-1] in ".!?", "must end with sentence punctuation"

    print(LINE)
    print(f"chars={len(LINE)} words={len(LINE.split())}")


if __name__ == "__main__":
    main()
