#!/usr/bin/env python3
"""Write one line -- an original one-sentence office joke -- to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "My manager scheduled a meeting to plan the meeting, then sent a follow-up email asking why nobody had time to attend the meeting about the meeting."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
