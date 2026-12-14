import os
from pathlib import Path

ENTRY = (
    "I'm at 3% because you scrolled reels beside a charger for an hour, "
    "apparently believing optimism was a power source."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
