"""Emit the battery's closing statement for the make.fun judge.

The program is deliberately tiny: one hand written line, checked against
the contest limits before it is written out, so a careless future edit
fails loudly here instead of silently at the gate.
"""

import os
from pathlib import Path

# Gate limits from the brief: at most 200 characters, at most 25 words.
MAX_CHARS = 200
MAX_WORDS = 25

# Final verdict. The charger stays in frame because dying next to the
# cure is the owner's fault, and "again" gives the battery a history of
# watching this exact evening repeat. Optimism as electricity is the
# punchline, so it lands last with nothing after it.
LAST_WORDS = (
    "I'm at 3% beside a perfectly good charger again: you scrolled "
    "reels for an hour, believing optimism counted as electricity."
)


def check_limits(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry is blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(line.split())} words, limit is {MAX_WORDS}")
    return line


def destination_folder() -> Path:
    """Where the grader expects the entry; overridable for local runs."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def deliver(line: str) -> Path:
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> None:
    deliver(check_limits(LAST_WORDS))


if __name__ == "__main__":
    main()
