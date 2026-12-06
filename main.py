#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single original warning label (one sentence, one line) to
$MAKEFUN_OUTPUT/entry.txt (default /output/entry.txt).

Standard library only. Deterministic: the same bytes on every run.
"""

import os

LABEL = (
    "WARNING: I have logged every time you said 'just one more episode,' "
    "and my records show you have not meant it once since 2023."
)

MAX_CHARS = 200


def main() -> None:
    # Gate validation, mirroring the sealed scorer:
    # UTF-8 text of 1 to 200 characters, not only white space.
    if not (1 <= len(LABEL) <= MAX_CHARS):
        raise ValueError(
            f"label must be 1-{MAX_CHARS} characters, got {len(LABEL)}"
        )
    if not LABEL.strip():
        raise ValueError("label must not be only white space")
    if "\n" in LABEL or "\r" in LABEL:
        raise ValueError("label must be exactly one line")
    # Strict UTF-8 round-trip: the gate reads the file as UTF-8 text.
    LABEL.encode("utf-8", errors="strict")

    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LABEL)


if __name__ == "__main__":
    main()
