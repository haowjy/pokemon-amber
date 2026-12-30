#!/usr/bin/env python3
"""Rebuild clean/: every chapter without comments, links or front matter, for reading.

Run from anywhere: python3 scripts/clean_chapters.py
Edit the chapters in story/, never the copies here; each run replaces them.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / ".mars/skills/iceberg-theory/resources/clean_read.py"
OUT = ROOT / "clean"
FRONT_MATTER = re.compile(r"\A---\n.*?\n---\n+", re.S)


def main() -> None:
    if not TOOL.exists():
        sys.exit("The writing tools aren't installed here. Run: meridian mars sync")
    chapters = sorted((ROOT / "story").glob("[0-9]*.md"))
    cleaned = {}
    for chapter in chapters:
        run = subprocess.run(
            [sys.executable, str(TOOL), str(chapter)], capture_output=True, text=True
        )
        if run.returncode:
            sys.exit(f"{chapter.name}: {run.stderr.strip()}")
        cleaned[chapter.name] = FRONT_MATTER.sub("", run.stdout)

    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("[0-9]*.md"):
        old.unlink()
    for name, text in cleaned.items():
        (OUT / name).write_text(text, encoding="utf-8")
    print(f"{len(cleaned)} clean chapters in {OUT}")


if __name__ == "__main__":
    main()
