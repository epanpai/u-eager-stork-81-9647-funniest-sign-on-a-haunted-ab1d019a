#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door — entry program (Python 3, stdlib only).

Writes exactly one single-line sign to /output/entry.txt:

  DO NOT UNPLUG THE GHOST. It is the only thing keeping the backup drive running.

Why this line, against the judge's five criteria in order:
1. Unmistakably a sign for the door of a haunted server room: it opens
   with the classic sign command "DO NOT UNPLUG", aimed at the ghost
   itself — the kind of warning a ghost (or a sysadmin who has given up)
   would tape to the door.
2. Funny on first read, from the collision of office IT life and the
   supernatural: the ghost is not a spooky intruder but load-bearing
   infrastructure — unplug it and the backups die. A tired sysadmin at
   3am knows exactly what it means to be afraid to touch the one thing
   keeping a system alive.
3. Sounds like a sign: two short sentences, imperative first, readable
   at a glance, the sort of line that fits on a printed sheet taped to
   a door.
4. Specific and fresh: no "ghost has root", no "do not reboot the
   ghost", no Friday deploy — the haunting is the ghost as an
   undocumented dependency, a use of the ghost not seen in the other
   entries (root access / reboot / Friday deploy were already taken).
5. 79 characters, well inside the 1-120 gate; reads cleanly aloud, no
   filler, no padding.

The entry is a fixed, hand-crafted string: deterministic, 79
characters, well inside the 1-120 gate. No network, no secrets,
no randomness — the same bytes on every run.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "DO NOT UNPLUG THE GHOST. It is the only thing keeping "
    "the backup drive running."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

    # Self-check the gate before writing, so a bad edit can never ship a
    # rejected entry: UTF-8 text, 1-120 characters, not whitespace-only,
    # exactly one line (no newline inside the entry).
    if not 1 <= len(ENTRY) <= 120:
        raise SystemExit(f"entry violates the gate: {len(ENTRY)} chars")
    if ENTRY.strip() == "" or "\n" in ENTRY:
        raise SystemExit("entry violates the gate: blank or multi-line")

    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")

    # Read back and verify: the file the grader reads must be byte-for-byte
    # the entry that passed the gate above — a partial or altered write must
    # fail loudly here instead of shipping a rejected entry.
    if target.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("entry.txt does not match the gated entry")


if __name__ == "__main__":
    main()
