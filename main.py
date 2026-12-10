#!/usr/bin/env python3
"""Write a one-line AI-agent standup status to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Shipped: reset emails now arrive before they expire. "
    "Working: deleting 47 duplicate calendar invites I sent. "
    "Blocked: human's in a meeting about meetings."
)


def validate(entry: str) -> str:
    """Return the entry with its trailing newline, or raise if it breaks the gate."""
    if entry != entry.strip() or not entry:
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    for label in ("Shipped:", "Working:", "Blocked:"):
        if label not in entry:
            raise ValueError(f"entry must report all three parts; missing {label}")
    text = entry + "\n"
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars incl. newline, got {len(text)}")
    if text.count("\n") != 1 or "\r" in text:
        raise ValueError("entry must be a single LF-terminated line")
    text.encode("utf-8")  # gate requires UTF-8; fail loudly if not encodable
    return text


def main() -> None:
    text = validate(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd()).expanduser()
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # Write raw bytes so reruns are byte-identical on any platform.
    output_path.write_bytes(text.encode("utf-8"))
    os.chmod(output_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
