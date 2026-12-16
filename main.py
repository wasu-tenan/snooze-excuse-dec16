"""Snoozed for the Penguin Q&A — one-line entry for make.fun bounty u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582.

The winning line was picked from six candidates (see ../candidates.md):
it front-loads a proper noun, an exact number/time and a named
human or object, then lands a specific twist in the final clause.
Cap is a tight 120 characters, so every word has to earn its place.
"""

import os
from pathlib import Path

ENTRY = (
    'My 6:30 alarm cut my TED Talk to 400 Antarctic penguins just as they took notes, so I hit snooze for the Q&A.'
)
MAX_CHARS = 120


def main() -> None:
    """Write the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, cap {MAX_CHARS}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
