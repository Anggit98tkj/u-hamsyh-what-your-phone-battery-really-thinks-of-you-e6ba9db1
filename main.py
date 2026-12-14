import os
from pathlib import Path

ENTRY = (
    'You saw 20%, said "five more minutes," watched forty reels, '
    "and now I'm at 3% holding your only train ticket hostage."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
