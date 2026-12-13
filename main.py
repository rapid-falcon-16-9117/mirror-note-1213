"""Leave one small mirror note in the make.fun output folder."""

import os
from pathlib import Path


NOTE = (
    "Pancakes at 8:00, kiddo — day 214 of you stealing my hoodie, "
    "and somehow it still looks braver on you. — Dad"
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    assert 1 <= len(NOTE) <= 140, f"note is {len(NOTE)} characters; limit is 140"
    assert "\n" not in NOTE, "mirror note must stay on one line"
    destination().write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
