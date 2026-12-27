#!/usr/bin/env python3
"""Forgot Your Password Again: The One-Line Excuse.

Writes the one-line excuse to /output/entry.txt when /output exists,
otherwise to output/entry.txt relative to the current directory.
"""

import os
import tempfile
from pathlib import Path

LINE = (
    "It's my wedding anniversary: I use the Jakarta date, my wife "
    "swears by the Bali one, and this login screen sides with her."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if LINE != LINE.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be 1..140 characters, got {len(LINE)}")

    output_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"

    # Atomic write: write to a temp file in the same directory, then replace.
    fd, tmp_name = tempfile.mkstemp(dir=str(output_dir), prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise

    os.chmod(target, 0o644)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
