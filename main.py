#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one funny one-line excuse for missing the morning standup
to /output/entry.txt.

The line: a cat walks across the keyboard, joins the call, and gets
promoted to scrum master before the owner can log in. Concrete detail
(cat, keyboard, scrum master), an unexpected twist (the promotion),
and it lands in a single breath.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"

def build_line() -> str:
    """Return the final one-line standup excuse."""
    return (
        "I missed standup because my cat walked across my keyboard, "
        "joined the call, and got promoted to scrum master "
        "before I could log in."
    )


def main() -> int:
    line = build_line()
    # Gate self-check: 1-180 characters, UTF-8, not only whitespace.
    if not (1 <= len(line) <= 180) or not line.strip():
        print(f"gate failed: {len(line)} characters", file=sys.stderr)
        return 1
    line.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
