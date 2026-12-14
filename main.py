#!/usr/bin/env python3
"""Write one deterministic oversleeping excuse to /output/entry.txt."""

import os

ENTRY = (
    "I dreamed I'd showered, dressed and caught the 7:10 bus, so my "
    "body marked the morning complete and stayed in bed."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
