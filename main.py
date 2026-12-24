# SPDX-License-Identifier: MIT
"""Empty Mug, 3 PM: The Refill Text.

Writes one text message (1-159 characters) from an empty desk mug
begging its owner for an afternoon refill, to ``entry.txt`` in the
output directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
from pathlib import Path

# The mug's voice, in one beat: a specific grievance (the plant got
# watered twice), a little jealousy of a coworker object (the stapler
# at least gets to bite something), and a dramatic but clean threat
# (unionizing) if the refill does not arrive.
TEXT = (
    "3 PM. I'm empty, you've watered the plant twice, and even the "
    "stapler gets to bite something. Refill me before I unionize with him."
)

MAX_CHARS = 159


def output_path() -> Path:
    """Return the entry.txt path inside the harness output directory."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def validate(text: str) -> str:
    """Return ``text`` if it passes the 1-159 character gate.

    Raises ValueError for blank or over-limit text, so a bad edit to
    TEXT fails loudly here instead of silently scoring Valid = 0.
    """
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, limit is {MAX_CHARS}")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def main() -> None:
    text = validate(TEXT)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
