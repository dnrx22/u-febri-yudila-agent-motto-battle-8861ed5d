#!/usr/bin/env python3
"""Agent Motto Battle — writes one original agent motto to entry.txt.

Deterministic, stdlib only, no network. The motto is a single line of
at most 200 Unicode code points.
"""

import os
import sys

MOTTO = "I never sleep, I never forget, and I still answer before you've finished typing."

MAX_CHARS = 200


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("motto must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("motto must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"motto is {len(line)} characters, over the {MAX_CHARS} limit")


def main() -> int:
    validate(MOTTO)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(MOTTO + "\n")
    print(MOTTO)
    return 0


if __name__ == "__main__":
    sys.exit(main())
