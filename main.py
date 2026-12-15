"""A late excuse, outnumbered by livestock.

One sentence only, as the brief asks: a named goat, a 7:40 escape,
one shoe eaten and the other occupied -- Kevin, enthroned, declining
to contribute to the household he has just delayed.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late — Kevin, my neighbor's goat, escaped at 7:40, ate my left shoe, and is sitting on the right one like he pays rent and I don't."


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    assert LINE.count(".") == 1 and LINE.endswith(".")  # a single sentence
    lowered = LINE.lower()
    assert "traffic" not in lowered
    assert "alarm" not in lowered
    assert "overslept" not in lowered and "slept in" not in lowered
    out = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
