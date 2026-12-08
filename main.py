#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — MakeFun entry.

Writes one line of advice (1-120 chars) for someone starting over to
/output/entry.txt.

Judged pairwise on: (1) one-line advice for someone starting over that
a person could act on that day; (2) warmth — kindly said, not a
lecture; (3) a real insight about beginning again, not vague
encouragement; (4) freshness — no worn phrases about journeys,
chapters or silver linings; (5) craft — concise, rhythmic, easy to
remember and repeat.

Chosen line (see CANDIDATES.md for the candidates and the pick
rationale):
    "Start over by doing one small thing well today — a finished step
    is worth more than a perfect plan."
"""

import os
import sys

LINE = "Start over by doing one small thing well today — a finished step is worth more than a perfect plan."
MAX_CHARS = 120


def main() -> int:
    # Self-check against the gate: 1-120 UTF-8 characters, not whitespace-only, one sentence.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is only whitespace", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        # Local runs may not have a writable /output; fall back next to the script.
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)

    # Round-trip validation: read the file back and verify it is exactly
    # the chosen line — within the gate, byte-identical.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("round-trip mismatch: file content differs from LINE", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= MAX_CHARS):
        print(f"written line is {len(back)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
