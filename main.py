"""The router explains itself, once, in writing.

Writes a single excuse (at most 160 characters) to /output/entry.txt,
which is where the competition harness reads it.
"""

import os

# The fridge outranks the caller: it has never performed the ritual.
EXCUSE = (
    "I dropped your call because the smart fridge was updating, and unlike "
    "you it has never unplugged me, counted to ten, and called itself "
    "tech support."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def check(line: str) -> str:
    """Return the line if it fits the gate, else raise."""
    if not line.strip():
        raise ValueError("excuse is blank")
    if "\n" in line:
        raise ValueError("excuse must be one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    line = check(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"{len(line)} characters")


if __name__ == "__main__":
    main()
