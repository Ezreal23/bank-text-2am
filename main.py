#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner — entry generator.

Writes a single one-line text (under 180 characters) that a bank
account would send its owner at 2 A.M. after an impulse purchase.
Deterministic, standard library only, no network or model calls.
"""

import os
from pathlib import Path

LINE = (
    "2:07 AM. $189 for a life-size haunted doll off eBay?? We have "
    "$11.42 left. Fine — she can haunt the landlord when rent's due Friday."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert len(LINE) < 180, f"line too long: {len(LINE)} chars"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
