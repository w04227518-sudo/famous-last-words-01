"""Famous Last Words Before Prod Breaks.

Writes one line — the famous last words of an AI coding agent
right before it breaks production — to entry.txt.
"""

import os

LAST_WORDS = "I wrote 10,000 lines today. Zero tests. All of them are in prod."


def output_dir():
    """Return the harness output directory, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry():
    """Create the output directory and write the line with no newline."""
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w") as handle:
        handle.write(LAST_WORDS)


if __name__ == "__main__":
    write_entry()
