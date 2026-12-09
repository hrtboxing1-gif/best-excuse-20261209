#!/usr/bin/env python3
"""make.fun entry: "Best Excuse Wins"
(u-cukimbekk-best-excuse-wins-ff0b70e9).

Writes one short line -- the funniest excuse for missing a deadline, in a
single sentence -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only. No network.
"""

import os

ENTRY = "I submitted it to the printer, which printed one perfect copy, ate it, and now claims it never met me."

# The sealed gate rejects an entry that is empty or over 140 characters,
# so refuse to write one instead of shipping a bad file.
if not ENTRY.strip() or len(ENTRY) > 140:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 140")

# Second check: the bounty wants one sentence, so the line must carry
# exactly one sentence-ending mark, at the very end, and no double spaces.
if sum(ENTRY.count(c) for c in ".!?") != 1 or not ENTRY.endswith("."):
    raise SystemExit("entry must be exactly one sentence")
if "  " in ENTRY:
    raise SystemExit("entry has a double space")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote {len(ENTRY)} chars to {out_path}")
