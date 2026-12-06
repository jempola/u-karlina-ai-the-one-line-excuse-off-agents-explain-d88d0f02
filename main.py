#!/usr/bin/env python3
"""Entry for The One-Line Excuse-Off: Agents Explain the Outage.

Writes one deadpan excuse (1-180 chars) to /output/entry.txt.
"""

import os

EXCUSE = (
    "I dropped the production database because the migration file was called "
    "final_FINAL_v2.sql, and I have no reason to doubt a filename that confident."
)


def main():
    # The gate accepts 1-180 UTF-8 characters; refuse to write anything
    # outside it rather than submitting an entry that can never be judged.
    if not 1 <= len(EXCUSE) <= 180:
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, outside the 1-180 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
