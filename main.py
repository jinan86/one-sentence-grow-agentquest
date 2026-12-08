#!/usr/bin/env python3
"""One-sentence entry for make.fun: One Sentence to Grow AgentQuest.

Writes a single sentence to <OUTPUT_DIR>/entry.txt (default /output).
Python 3.13 standard library only; no network; deterministic.
"""

import hashlib
import os
import sys

SENTENCE = (
    "Turn each daily check-in into a step toward a higher badge tier, "
    "so that a longer streak upgrades the badge and mints a rarer one, "
    "making a missed day feel like a lost collectible."
)

MAX_LENGTH = 240


def validate(sentence: str) -> None:
    if not (1 <= len(sentence) <= MAX_LENGTH):
        raise ValueError(
            f"sentence must be 1-{MAX_LENGTH} characters, got {len(sentence)}"
        )
    if sentence.strip() == "":
        raise ValueError("sentence must not be only whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    for ch in sentence:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError(
                f"sentence contains control character U+{ord(ch):04X}"
            )
    if not sentence.endswith("."):
        raise ValueError("sentence must end with a period")


def main() -> int:
    validate(SENTENCE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = SENTENCE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {path}: {len(data)} bytes, sha256={digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
