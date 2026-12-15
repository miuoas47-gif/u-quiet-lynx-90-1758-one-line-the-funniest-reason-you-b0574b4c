#!/usr/bin/env python3
"""Print one funny reason for running late today."""

import os
from pathlib import Path

# Specific time, escalating absurdity, deadpan toll as the punchline.
LINE = (
    "I'm late because at 7:42 a.m. my neighbor's goat climbed into my "
    "open car, ate my parking pass, and refused to leave until I paid "
    "a toll of exactly one granola bar."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write fixed bytes so entry.txt is byte-identical on every run.
    (output_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
