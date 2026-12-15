"""Emit the competition entry line for make.fun's 'The Honest Excuse'.

Reads the verbatim UTF-8 contents of ``line.txt`` located alongside this script
and writes them deterministically to ``entry.txt`` inside the target output
directory (``MAKEFUN_OUTPUT_DIR`` if set, otherwise ``/output``) with mode 0644.

The entry text is resolved relative to this file so execution works from any
working directory without external dependencies.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the co-located line.txt verbatim to <output_dir>/entry.txt."""
    # Resolve line.txt relative to this script so execution is independent of cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"

    # Create the destination directory on demand so fresh runs never fail.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Preserve exact bytes (including UTF-8 encoding and trailing newline).
    output_path = output_dir / "entry.txt"
    entry_bytes = source_path.read_bytes()
    output_path.write_bytes(entry_bytes)

    # Enforce world-readable permissions (0644) regardless of the process umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
