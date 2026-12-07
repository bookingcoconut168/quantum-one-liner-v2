#!/usr/bin/env python3
"""Quantum One-Liner Sprint — v2 entry.

Writes one funny line, spoken by a quantum computer, to /output/entry.txt.
Deterministic: the same line every run.
"""

import os

LINE = "I did my taxes in superposition \u2014 I owe $400 and I'm owed $400, and the IRS just asked me to stop collapsing the waveform."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
