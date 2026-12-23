#!/usr/bin/env python3
"""Check that every file named as the deliverable of a [COMPLETED] ticket exists.

It does not check that the file does what the ticket says.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
missing = []
for ticket in sorted((ROOT / "tickets").glob("*.md")):
    text = ticket.read_text(encoding="utf-8")
    if "[COMPLETED]" not in text:
        continue
    for line in re.findall(r"Target Deliverables?:\*\* (.*)", text):
        for name in re.findall(r"`([^`]+)`", line):
            # A path may start with the name of another repository of the workspace.
            if not (ROOT / name).exists() and not (ROOT.parent / name).exists():
                missing.append(f"{ticket.name}: {name}")
if missing:
    print("Completed tickets whose file does not exist:", *missing, sep="\n  ")
    sys.exit(1)
print("Every completed ticket names an existing file.")
