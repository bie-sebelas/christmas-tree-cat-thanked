"""Cat Got Thanked Instead.

The Christmas tree's own complaint on Christmas morning: it held
214 ornaments, 9 metres of lights and Maya's crooked star since
December 1, yet at 6:03 a.m. the cat was thanked for helping
while the tree was watered last.
"""

import os
from pathlib import Path

LINE = (
    "I held 214 ornaments, 9 metres of lights and Maya's crooked star "
    "since December 1, and at 6:03 a.m. the cat got thanked for "
    "'helping' while I got watered last."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "the line must fit the 200 character cap"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
