import os
from pathlib import Path

LINE = (
    "Every night I look under the bed before I turn off the lamp. "
    "Last night a note lay there, in my own handwriting: Don't look up."
)

assert LINE.count(". ") == 1 and LINE.endswith("."), "exactly two sentences"
assert 1 <= len(LINE) <= 400, "gate allows at most 400 characters"

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
