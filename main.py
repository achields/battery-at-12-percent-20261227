#!/usr/bin/env python3
"""The battery explains itself, in one line, at 12 percent.

Phones warn at 20 percent and again at 10. Dying at 12 is dying in
the gap between the two warnings, and the excuse makes that gap the
punchline: each side ignored one warning, so they met in between.
"""

import os
import sys

LINE = "You ignored 20%. I ignored 10%. We met at 12%."
LIMIT = 140


def check_line(text):
    """Gate checks: one line, trimmed, inside the character limit."""
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if text != text.strip() or not text:
        return "entry must be non-empty without padding"
    if len(text) > LIMIT:
        return "entry is %d chars, limit is %d" % (len(text), LIMIT)
    for beat in ("20%", "10%", "12%"):
        if beat not in text:
            return "the joke lost its " + beat + " beat"
    return None


def main():
    problem = check_line(LINE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(target, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE or check_line(written):
        print("written line failed its own gate", file=sys.stderr)
        return 1
    beats = [LINE.index(beat) for beat in ("20%", "10%", "12%")]
    assert beats == sorted(beats), "warnings must land in order"
    print("OK entry.txt %d chars: %s" % (len(LINE), LINE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
