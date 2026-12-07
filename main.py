#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun bounty entry.

Writes a single line (140 characters or fewer): the most convincing lie
a developer tells themselves right before shipping on a Friday.

Deterministic, standard library only, no network access. The entry is a
fixed string: the same bytes on every run, on any machine.
"""

import os

ENTRY = "Shipping Friday at 5pm because the bug can't hurt us if we're all offline when it wakes up."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
