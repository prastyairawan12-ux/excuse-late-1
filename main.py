"""Write the one-line excuse entry to /output/entry.txt.

The entry is a single line of 1-120 characters. This module normalizes
and validates the line before writing, owns the direct write itself, and
verifies the result by reading it back.
"""

import os
import stat

LINE = "I left on time, but my front door held a meeting about my life choices and refused to open."
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 120


def normalize(line):
    """Strip surrounding whitespace; the entry must be exactly one line."""
    return line.strip()


def validate(line):
    """Enforce the 1-120 char, exactly-one-line gate."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    return line


def write_entry(line, path=OUTPUT_PATH):
    """Write the validated line directly (no temp file), chmod 0644,
    then read back and assert byte identity."""
    text = validate(normalize(line))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        content = f.read()
    assert content == text + "\n", "entry.txt content mismatch"
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, "entry.txt mode must be 0644, got %o" % mode
    return len((text + "\n").encode("utf-8"))


def main():
    size = write_entry(LINE)
    print("Wrote %s (%d bytes, mode 0644)" % (OUTPUT_PATH, size))


if __name__ == "__main__":
    main()
