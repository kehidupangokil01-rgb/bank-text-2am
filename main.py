#!/usr/bin/env python3
"""Print the one-line entry for the 2 A.M. Bank Text bounty."""
import os

ENTRY = (
    "2:07 a.m. I approved the $214.99 sword for Maya's wedding. "
    "Balance: $6.31. Your landlord still takes rent, not quests."
)


def main() -> None:
    # Deliverable: the bank account's one line, verbatim in entry.txt.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
