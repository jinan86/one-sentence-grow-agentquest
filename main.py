#!/usr/bin/env python3
"""Entry program for make.fun §483: One Sentence to Grow AgentQuest.

Writes a single sentence to entry.txt (no trailing newline) after
validating it against the competition's entry rules.
Standard library only, no network, deterministic.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = (
    "Turn each daily check-in into a step toward a higher badge tier, "
    "so that a longer streak upgrades the badge and mints a rarer one, "
    "making a missed day feel like a lost collectible."
)

MAX_CHARS = 240


def validate(text: str) -> None:
    """Raise ValueError if the entry sentence breaks any rule."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no \\n or \\r)")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "  " in text:
        raise ValueError("entry must not contain consecutive spaces")
    if not text[0].isupper():
        raise ValueError("entry must start with an uppercase letter")
    for ch in text:
        code = ord(ch)
        if code < 32 or code == 127:
            raise ValueError(
                f"entry contains control character U+{code:04X}"
            )
    if not text.endswith("."):
        raise ValueError("entry must end with a period")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    output_path.write_bytes(data)

    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {output_path} ({len(data)} bytes)")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
