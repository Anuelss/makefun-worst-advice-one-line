"""Write the one-line entry for the worst-advice bounty.

The entry is a single confessional line of at most 140 characters:
the worst advice the writer actually followed, plus the damage.
It is written as UTF-8 text to /output/entry.txt by default.
For a local test, pass an output path as the first argument, or the
program falls back to ./output/entry.txt when /output is not writable.
"""

import os
import sys

ENTRY = (
    "'Wing it, notes kill charisma,' my brother said; as best man, "
    "I thanked the groom's ex-wife twice \u2014 live, on video."
)

MAX_CHARS = 140


def output_path():
    """Return the path the entry should be written to."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "/output/entry.txt"


def write_entry(path, text):
    """Write text to path, creating the parent directory first."""
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-empty line")
    path = output_path()
    try:
        write_entry(path, ENTRY)
    except OSError:
        if len(sys.argv) > 1:
            raise
        # Local fallback when /output cannot be created or written.
        path = os.path.join(os.getcwd(), "output", "entry.txt")
        write_entry(path, ENTRY)
    # Read the file back and verify it holds exactly the entry line.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY or not 1 <= len(written) <= MAX_CHARS:
        raise ValueError("written entry failed read-back verification")
    print(path)


if __name__ == "__main__":
    main()
