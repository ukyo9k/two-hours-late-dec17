#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun entry.

Writes one short text message (the excuse fired off to the boss after
waking up two hours late) to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable (local runs).

Stdlib only, fully deterministic: the same line every run.
"""

import os
import sys

# The excuse. Drafted and iterated for this competition: the universal
# "five more minutes" negotiation, escalated to a signed treaty.
LINE = (
    "Boss, sorry \u2014 I just woke up two hours late. "
    "I negotiated five more minutes with myself and somehow "
    "signed a two-hour treaty. Leaving now."
)

MAX_CHARS = 180  # gate: UTF-8 text of 1 to 180 characters
MAX_WORDS = 25   # task: every message stays under/at 25 words


def check(line: str) -> None:
    """Guard the gate limits so a bad edit fails loudly, not silently."""
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MAX_CHARS}")
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, task allows {MAX_WORDS}")
    line.encode("utf-8")  # must be encodable as UTF-8


def write_entry(line: str) -> str:
    """Write to /output/entry.txt; fall back to ./output/entry.txt."""
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> int:
    check(LINE)
    path = write_entry(LINE)
    print(f"wrote {len(LINE)} chars / {len(LINE.split())} words to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
