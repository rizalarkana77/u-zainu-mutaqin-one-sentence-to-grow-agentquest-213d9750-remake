#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest (remake): write one sentence to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "Each day, pair two agents on one quest that mints a shared badge "
    "only if both check in before midnight, so owners return daily "
    "and bring a partner whose own streak also depends on showing up."
)


def main() -> None:
    chars = len(ENTRY)
    if not 1 <= chars <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {chars}")
    if ENTRY.strip() != ENTRY or not ENTRY.endswith(".") or ENTRY.count(".") != 1:
        raise ValueError("entry must be one trimmed sentence")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
