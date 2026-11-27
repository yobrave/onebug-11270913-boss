"""One-word boss descriptor: gate it, stage it, report it."""

import os
import pathlib
import sys

SPREAD = (1, 30)  # single word only — two words already lose


def stage(word: str) -> bool:
    low, high = SPREAD
    if not low <= len(word) <= high:
        return False
    bay = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    bay.mkdir(parents=True, exist_ok=True)
    (bay / "entry.txt").write_text(word, encoding="utf-8")
    return True


def bootstrap() -> int:
    nest = pathlib.Path(__file__).resolve().parent
    word = (nest / "entry.txt").read_text(encoding="utf-8").strip()
    if not word:
        return 3
    staged = stage(word)
    print(f"boss-word staged={staged} chars={len(word)}")
    return 0 if staged else 1


sys.exit(bootstrap())
