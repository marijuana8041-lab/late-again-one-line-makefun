"""make.fun entry: Late Again: Funniest One-Line Excuse.

Writes a single line of text (at most 159 characters) to
/output/entry.txt. Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "My GPS said ten minutes. My GPS also said 'turn left' into a lake last week. I trusted it anyway — in this industry, we call that loyalty."

MAX_CHARS = 159


def main() -> None:
    line = ENTRY
    assert line and line.strip(), "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
