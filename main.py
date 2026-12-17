"""Your Pillow Texts You at Midnight — a make.fun bounty entry.

The joke: cooling-gel pillows market themselves on staying dry and
refreshing, but the sleeper knows the truth about that damp patch.
The pillow finally texts at midnight to set the record straight — the
wet spot is drool, not technology — and to point out that flipping it
to the cool side, the classic cover-up, fools nobody, least of all
the pillow now lying face-down in the evidence. Only a pillow could
send this text: it is the victim, the witness, and the crime scene.
"""

import os
import re
from pathlib import Path

LINE = (
    "That wet spot isn't my cooling gel working, it's your drool, "
    "and flipping me over isn't a fresh start for either of us."
)


def self_check(text: str) -> None:
    """Enforce the bounty gate: 1-140 chars, single line, ends with a
    period, and not only whitespace. Also reject links, list markers,
    and any extra sentence-ending punctuation beyond the final period,
    so the entry stays one plain sentence as the rules require."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain a link")
    stripped = text.lstrip()
    if stripped.startswith(("- ", "* ", "+ ", "• ")) or re.match(
        r"\d+[.)]\s", stripped
    ):
        raise ValueError("entry must not start with a list marker")
    if any(mark in text[:-1] for mark in ".!?"):
        raise ValueError(
            "entry must be one sentence: no sentence-ending "
            "punctuation before the final period"
        )


def main() -> None:
    self_check(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
