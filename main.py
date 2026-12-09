#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud -- make.fun entry.

Writes one text to /output/entry.txt (the path the program/v1
harness gates on: UTF-8 text of 1 to 140 characters): a sentence
of direct speech said out loud in a room and immediately
regretted, with one short sentence of context before it.

The text is fixed and hand-written: deterministic by construction,
so two runs write the same bytes. Standard library only, no
network, no environment reads, and no dependence on the working
directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided output
mount.
"""

import os
from pathlib import Path

# The entry. Revised from the first draft (an interviewee
# confessing "I stop listening when people bore me"): that scene
# is familiar and the line reads like a polished joke. The final
# text puts the reader in a room they can see at once -- a
# sister's wedding, the speaker mid-toast, wanting to honour the
# couple -- and lets the regret happen inside the spoken line
# itself: the sentence reaches for how the couple met, names her
# first fiance in front of everyone, and dies mid-clause, the way
# speech actually escapes before thought catches up.
LINE = (
    "At my sister's wedding, mid-toast, I said: "
    '"To the couple, who met because her first fiancé—"'
)

MAX_CHARS = 140


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
