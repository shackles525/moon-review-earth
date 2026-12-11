#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun entry.
Writes one line of at most 140 characters, in the Moon's voice,
to /output/entry.txt and prints it.
"""
import pathlib

TEXT = "Four billion years pulling your tides, and you finally stared back — then filled my dark with lights that never sleep."

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
# Read back what was written, so the printed line is exactly the entry.
print(pathlib.Path("/output/entry.txt").read_text(encoding="utf-8"))
