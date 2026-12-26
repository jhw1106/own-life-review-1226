"""Funniest One-Line Review of Your Own Life in 2026.

Writes a single critic-style sentence reviewing the writer's own year
to /output/entry.txt (at most 200 characters).
"""

import os
from pathlib import Path

REVIEW = (
    "Two stars: our hero spends 2026 'getting his life together', yet "
    "ends it fluent only in excuses, his gym card still in mint condition."
)


def output_path() -> Path:
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    line = " ".join(REVIEW.split())
    assert 1 <= len(line) <= 200, f"line is {len(line)} characters"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
