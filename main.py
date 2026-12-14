import os
from pathlib import Path

ENTRY = (
    "I'm at 3%: your 'five more minutes' at 20% bought forty reels, "
    "and now your train ticket dies with me."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
