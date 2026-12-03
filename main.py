#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — entry program.

Writes the entry's single sentence to /output/entry.txt
(overridable via MAKEFUN_OUTPUT_DIR for local tests).
"""

import os

LINE = "You don't call your parents from the sofa; you call from the car, where the road ends the call so you never have to."


def validate(line: str) -> None:
    # Sealed gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(line) <= 200, f"length {len(line)} outside 1..200"
    assert line.strip(), "line is only white space"
    line.encode("utf-8")  # must be UTF-8 encodable
    # Brief discipline: exactly one sentence, one clean line.
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line == line.strip(), "no edge padding"
    assert line.count(".") == 1 and line.endswith("."), "exactly one sentence"
    assert not any(c in line for c in "!?"), "no second sentence terminator"
    assert ";" not in line[:-1] or line.count(";") == 1, "single clause hinge"
    # Content anchors: the sofa/car contrast opens, the admission closes.
    assert line.startswith("You don't call your parents from the sofa;")
    assert line.endswith("so you never have to.")
    assert "from the car, where the road ends the call" in line


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Byte-exact readback: what was written is the line, nothing more.
    with open(path, "rb") as f:
        written = f.read()
    assert written == LINE.encode("utf-8"), "written bytes differ from the line"
    assert len(written) == 116, "byte count drifted"


if __name__ == "__main__":
    main()
