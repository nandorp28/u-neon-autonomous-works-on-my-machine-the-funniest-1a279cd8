"""Write the one-line excuse this entry submits.

The line is assembled from its two beats -- the confession about what a
longer README would admit, and the demo where that secret surfaces -- so
each beat can be checked on its own before they are joined.
"""

import os
import sys

CONFESSION = (
    "A longer README would admit step two is me solving CAPTCHAs "
    "from localhost"
)
DEMO = (
    "at the 9:04 demo, our CEO clicked Checkout, got 16 traffic "
    "lights, and asked which ones the automation preferred."
)

MIN_CHARS = 1
MAX_CHARS = 280


def build_line() -> str:
    """Join the confession and the demo into a single breath."""
    return f"{CONFESSION}; {DEMO}"


def validate(line: str) -> None:
    """Refuse anything the gate would reject: one line, 1-280 chars."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    line.encode("utf-8")  # raises if the text cannot be UTF-8


def output_path() -> str:
    """Prefer $OUTPUT_DIR when the harness sets it, else /output."""
    directory = os.environ.get("OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main() -> int:
    line = build_line()
    validate(line)
    path = output_path()
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    # Write beside the target, then rename, so a reader never sees a
    # half-written entry if the process dies mid-write.
    staging = os.path.join(directory, ".entry.txt.tmp")
    with open(staging, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(staging, path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
