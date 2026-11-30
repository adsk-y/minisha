"""Python wrapper around the small C SHA-256 implementation.

Build the CLI first with `make` (or `make minisha-cli`).
"""

from __future__ import annotations

import subprocess
from pathlib import Path

BINARY = Path(__file__).resolve().parent / "minisha-cli"


def hexdigest(data: bytes) -> str:
    """Return the lowercase hex SHA-256 of bytes."""
    if not BINARY.is_file():
        raise FileNotFoundError(f"C binary not found at {BINARY}; run make")
    proc = subprocess.run(
        [str(BINARY), "-"],
        input=data,
        capture_output=True,
        check=True,
    )
    return proc.stdout.decode("ascii").strip()


def file_hexdigest(path: str | Path) -> str:
    """Return the lowercase hex SHA-256 of a file's contents."""
    if not BINARY.is_file():
        raise FileNotFoundError(f"C binary not found at {BINARY}; run make")
    proc = subprocess.run(
        [str(BINARY), str(path)],
        capture_output=True,
        check=True,
    )
    return proc.stdout.decode("ascii").strip()
