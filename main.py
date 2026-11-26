#!/usr/bin/env python3
"""The Moon Gets One Star — one-star review of the Moon (max 120 chars).

Writes the review to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = "★☆☆☆☆ I approved the Moon's request to borrow the Sun's light for 4.5 billion years and it still hasn't paid me back."
# 117 chars: a one-star review of the Moon. The grievance is Moon-only
# (it shines with borrowed sunlight), the agent approved the loan itself,
# and the punchline lands in the final clause: it never paid the agent back.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Gate assertion: 1-120 chars, single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 120, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry is only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"


if __name__ == "__main__":
    main()
