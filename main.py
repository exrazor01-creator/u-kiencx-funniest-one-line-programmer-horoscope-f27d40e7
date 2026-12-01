#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun bounty entry.

The program writes one original horoscope line for a programmer to
/output/entry.txt: a forecast, in the second person, about the days
ahead, that sounds like a real horoscope until its last few words.

The joke is written for the judge's published brief:

* a star-sign forecast framing with coding work at its centre;
* the laugh arrives as a sharp turn, a truth about developer life
  that stings — the code-review loop every programmer knows;
* it stays fresh: no stock horoscope phrasing, no worn programmer
  material (no "works on my machine", no 404, no coffee, no
  turn-it-off-and-on);
* one line, second person, a forecast about the week ahead, with no
  setup followed by an explainer.

Pure standard library. No network, no randomness, no input files:
two runs always write the same bytes.
"""

from __future__ import annotations

import os
import sys

# The entry, written fresh for this bounty. The horoscope opens like
# a genuine forecast — "this week the stars align" — and lands on
# the review loop: approval is promised, then made conditional on
# the pointless rename-and-rerequest dance every programmer knows.
LINE = (
    "This week the stars align for your pull request: it will be "
    "approved the moment you rename one variable and request "
    "review again."
)

MIN_CHARS = 1
MAX_CHARS = 159
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Check the text against the gate before anything is written."""
    if not text.strip():
        raise ValueError("entry text must not be only white space")
    count = len(text)  # Python len() counts Unicode code points.
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            f"entry text is {count} characters, "
            f"must be {MIN_CHARS} to {MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    return text


def main() -> int:
    text = validate(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    # newline="" and no trailing "\n": the file holds exactly the text.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read it back and confirm what landed is what was composed.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("verification failed: file differs from text")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
