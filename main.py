"""One-line joke entry for make.fun's The Robots Moved In contest.

Writes one fixed joke to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).

The program is fully deterministic: it writes a single constant string,
reads no clock, no randomness, no network and no other file, and writes
no trailing newline, so the output is exactly one line of 123 characters.
"""

import os
from pathlib import Path

JOKE = "My robot vacuum has mapped the house so well it now cleans around me like I'm furniture it hasn't decided where to put yet."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
