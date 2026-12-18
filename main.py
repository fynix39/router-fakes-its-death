#!/usr/bin/env python3
"""Wi-Fi router confession: one line, written to entry.txt.

The router blinks through every late-night movie. It has seen the
same romantic scene rehearsed with a rotating cast, and every night
at the kiss it quietly drops the connection — not a failure, just a
small, polite need for a moment to itself.
"""

import os
from pathlib import Path

LINE = (
    "I die at the kiss every night because I've watched you rehearse "
    "it with three people and I needed a moment."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
