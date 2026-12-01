#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Placard from 3026": a single-sentence museum wall
card for the television remote control, chosen over air-fryer, fitted-sheet
and charging-cable drafts because the palm-striking repair ritual is the
most specific, self-contained joke in a flat curatorial voice.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "Television remote control, 2026: a hand-held plastic panel, powered by two AA batteries, with which viewers changed channels from the sofa without rising, and which they struck against the palm when it faltered, in the belief that this repaired it."
TEXT = LINE + "\n"
MAX_CHARS = 280


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
