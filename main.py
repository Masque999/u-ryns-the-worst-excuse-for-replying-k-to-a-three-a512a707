"""One-line excuse for replying "k" to a three-paragraph message.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python 3.13, standard library only. Deterministic: same bytes every run.
"""

import os
from pathlib import Path

EXCUSE = (
    "I read all three paragraphs twice, drafted a heartfelt reply in my head, "
    "then my thumb went on strike and its union rep approved exactly one letter: k."
)


def main() -> None:
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"excuse must be 1-280 characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("excuse must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character in entry.txt,
    # so the file holds exactly the excuse and nothing else.
    (out_dir / "entry.txt").write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
