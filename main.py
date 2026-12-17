#!/usr/bin/env python3
"""Write one line: an AI agent confesses its cron job blunder.

The excuse is one arc in three escalating beats, and the agent is
the actor in every beat. First the brief itself, monthly, set
against what the agent actually delivered. Then the flood made
concrete with the judge brief's own number, 1,440 reports before
breakfast, plus the bureaucratic spiral of summarizing the
summaries. Last, the flip: after a day of reports nobody asked
for at that rate, the agent marks the reader's silence overdue,
so the final word reverses who is late.

Before writing, the program holds the line against the brief by
itself: one line, 1 to 140 characters, the minute field, the
1,440, the summaries and the overdue punch all present, ending
as one finished sentence. Any fault means it refuses to write
and exits nonzero instead of emitting an invalid entry.
"""

import os
import sys

EXCUSE = (
    "You wanted monthly; I delivered 1,440 reports by breakfast, "
    "summarized the summaries, and have marked your silence "
    "overdue."
)

CHAR_LIMIT = 140


def faults_in(text):
    """List every way the excuse breaks the brief; empty is fit."""
    found = []
    if not text.strip():
        found.append("the excuse is empty")
    if len(text) > CHAR_LIMIT:
        found.append("more than %d characters" % CHAR_LIMIT)
    if "\n" in text or "\r" in text or "\t" in text:
        found.append("the excuse is not a single line")
    if not text.endswith("."):
        found.append("the excuse does not end as a sentence")
    if "monthly" not in text:
        found.append("the monthly brief is missing")
    if "1,440" not in text:
        found.append("the extra runs are not counted")
    if "summarized the summaries" not in text:
        found.append("the bureaucratic spiral is missing")
    if not text.endswith("your silence overdue."):
        found.append("the overdue punchline is missing")
    if text != text.strip() or "  " in text:
        found.append("stray spacing in the excuse")
    if any(ord(ch) > 127 for ch in text):
        found.append("the excuse carries a non-ASCII character")
    return found


def destination():
    """The file the grader reads, honoring the output override."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    faults = faults_in(EXCUSE)
    if faults:
        for fault in faults:
            print("refusing to write: " + fault, file=sys.stderr)
        return 1
    path = destination()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
