#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes one fixed commit-message line to /output/entry.txt.
Python stdlib only. No network, no clock, no randomness, no environment
input: the output is byte-identical on every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "fix: prod down \u2014 I rotated prod's database password at 08:15 "
    "to lock out Friday's attacker and the attacker was me, logged in "
    "since Friday"
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write landed intact: a truncated or corrupted entry
    # would silently fail the bounty gates, so fail loudly instead.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"entry mismatch: wrote {len(written)} chars, "
            f"expected {len(ENTRY)}"
        )


if __name__ == "__main__":
    main()
