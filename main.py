#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life — round 3 entry."""

import os

LINE = (
    "Tip: your freezer holds three identical mystery soups; "
    "defrosting one is a boss fight with no save point."
)


def main() -> None:
    # Gate guard: one sentence, 1-160 chars, at most 25 words, no double spaces.
    assert 1 <= len(LINE) <= 160, "line outside the 1-160 char gate"
    assert len(LINE.split()) <= 25, "line over the 25-word cap"
    assert "\n" not in LINE and "  " not in LINE, "line must be one clean sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
