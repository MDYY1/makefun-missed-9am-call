"""Missed the 9 AM Call? Best One-Line Excuse Wins: writes the line to /output/entry.txt."""

import pathlib

TEXT = "Dialled in at 8:58. The passcode had rotated. I spent the call unmuted in the lobby, being told I was not in the call."

def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")

write_entry()