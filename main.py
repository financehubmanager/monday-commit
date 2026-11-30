#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes one fixed commit-message line to /output/entry.txt.
Python stdlib only. No network, no clock, no randomness, no environment
input: the output is byte-identical on every run.
"""

import os

ENTRY = (
    "fix: prod down \u2014 I renamed the database 'prod-old' on Friday "
    "to scare myself into being careful, then deleted 'prod-old' at "
    "08:47 this morning to clean up"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
