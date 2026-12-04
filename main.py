#!/usr/bin/env python3
"""One Command, Every Day — make.fun entry.

Writes a single line (1-200 chars) naming one terminal command a working
developer reaches for every day and the everyday moment it saves time.
Python 3.13 standard library only, deterministic, no input, no network.
"""

import os

ENTRY = (
    "Dev server won't start \u2014 port 3000 taken again: "
    "`lsof -ti :3000 | xargs kill` frees it in one second, "
    "three times a week, instead of two minutes hunting the PID by hand."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 200):
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-200 chars")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
