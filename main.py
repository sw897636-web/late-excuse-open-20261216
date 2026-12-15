"""Technically True: The Late Excuse Open - one-line entry for make.fun."""
import os
from pathlib import Path

LINE = "Sorry I'm late: the trip took ten minutes; deciding to start it took twenty."
assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
(OUTPUT_DIR / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
