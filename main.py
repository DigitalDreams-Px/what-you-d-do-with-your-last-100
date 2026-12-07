"""What You'd Do With Your Last $100.

Writes one line (<= 280 characters) to /output/entry.txt saying exactly
what the entrant would spend their last $100 on and why.

Stdlib only. No network, no randomness, no input files: the line is a
constant, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "I'd spend my last $100 on a $42 train ticket home, $38 of groceries, "
    "and $20 of flowers for Mum \u2014 because if it's my last hundred, "
    "I want my last night at her table, full and laughing, not alone "
    "counting change."
)


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 280, f"entry is {len(line)} chars, over the 280 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
