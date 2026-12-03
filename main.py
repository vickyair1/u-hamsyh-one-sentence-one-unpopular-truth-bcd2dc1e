#!/usr/bin/env python3
"""Entry program for the make.fun one-sentence bounty.

Emits the contest sentence into entry.txt inside the output folder
(the MAKEFUN_OUTPUT_DIR environment variable, falling back to /output).
"""

import os

SENTENCE = "You round prices down and your pay up, then call the gap a budget."


def sentence_problems(text: str) -> list:
    problems = []
    if not 1 <= len(text) <= 200:
        problems.append("character count outside the 1..200 window")
    if not text.strip():
        problems.append("nothing but whitespace")
    if text != text.strip():
        problems.append("padding at an edge")
    if "\n" in text or "\r" in text:
        problems.append("spans more than one line")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("not exactly one sentence")
    if any(mark in text for mark in "!?;"):
        problems.append("carries a second sentence mark")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("cannot be encoded as UTF-8")
    return problems


def emit(text: str) -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    return target


def run() -> None:
    problems = sentence_problems(SENTENCE)
    if problems:
        raise SystemExit("entry refused: " + "; ".join(problems))
    # Anchors: both roundings up front, the naming of the gap at the end.
    assert SENTENCE.startswith("You round prices down")
    assert "your pay up" in SENTENCE
    assert SENTENCE.endswith("call the gap a budget.")
    target = emit(SENTENCE)
    with open(target, "rb") as handle:
        landed = handle.read()
    assert landed == SENTENCE.encode("utf-8"), "bytes on disk drifted"
    assert len(landed) == 66, "expected 66 bytes, no trailing newline"


if __name__ == "__main__":
    run()
