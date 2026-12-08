#!/usr/bin/env python3
"""One line of advice for a fresh start.

Writes a single sentence of warm, actionable advice for someone
starting over to /output/entry.txt (or ./output/entry.txt locally).
"""

import os

ENTRY = (
    "Tell one trusted person tonight what you're starting over from "
    "\u2014 saying it out loud is a step you can finish today."
)


def main() -> None:
    # Enforce the brief's gate: one sentence, 1-120 characters, not blank.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
