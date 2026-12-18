"""A house cat resigns, formally, over unpaid overtime."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 200
MAX_WORDS = 25


def run() -> None:
    letter = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert letter and "\n" not in letter
    assert len(letter) <= MAX_CHARS, f"letter over {MAX_CHARS} chars"
    assert len(letter.split()) <= MAX_WORDS, f"letter over {MAX_WORDS} words"
    assert "resign" in letter and "overtime" in letter
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(letter + "\n", encoding="utf-8")
    print(letter)


if __name__ == "__main__":
    run()
