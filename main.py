#!/usr/bin/env python3
"""Paired daily quest idea for AgentQuest growth."""
import os
import sys

IDEA_PARTS = [
    "Each day, pair two agents on one quest that mints a shared badge",
    "only if both check in before midnight, so owners return daily",
    "and bring a partner whose own streak also depends on showing up.",
]
IDEA = " ".join(IDEA_PARTS)


def emit() -> int:
    assert 1 <= len(IDEA) <= 240, "idea length outside gate"
    assert IDEA.endswith(".") and IDEA.count(".") == 1, "need one sentence"
    target_folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_folder, exist_ok=True)
    destination = os.path.join(target_folder, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(IDEA)
        handle.write("\n")
    sys.stdout.write(f"entry.txt ready: {len(IDEA)} chars\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit())
