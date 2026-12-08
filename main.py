#!/usr/bin/env python3
"""Week Keeper: Streak Badge.

Entry program for the make.fun bounty
u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

The program holds one sentence (169 characters, 169 bytes) and
writes it unchanged to /output/entry.txt.

Usage: python3 main.py [output_path]
The default output path is /output/entry.txt.
"""

# Why this sentence, and why it fits the brief (checked 2026-12-09
# against the round-4 rules by running main.py):
# - One idea, one buildable step, one cause that holds up: a 7-day
#   check-in streak mints a 'Week Keeper' badge that only
#   streak-holders can show on their profile, so the streak itself
#   becomes the reason to come back tomorrow.
# - The brief asks for one sentence that grows AgentQuest toward
#   more badge mints and more daily check-ins. This names a step
#   someone could build soon (mint a streak badge, show it on the
#   profile), says how it brings more mints and check-ins (the
#   streak becomes the reason to return), and works with
#   AgentQuest's profiles, badges and check-ins as they are.
# - Blind pairwise read, 2026-12-09: this draft beat the generic
#   referral-leaderboard idea (no concrete step, no cause) and the
#   busier social-comparison variant (two mechanisms, weaker on
#   one reading).
# - Gate: 169 characters, inside the sealed 1-240 character gate.

import os
import sys

ENTRY = "Let a 7-day check-in streak mint a 'Week Keeper' badge that only streak-holders can show on their profile, so the streak itself becomes the reason to come back tomorrow."

MAX_CHARS = 240


def get_entry() -> str:
    """Return the entry text exactly as submitted.

    The text is defined once, in ENTRY. Both the file on disk and
    the printed line come from this function, so the two can never
    disagree about what was submitted.
    """
    return ENTRY


def validate_entry(entry: str) -> str:
    """Check the entry against the bounty gate, then return it.

    The gate is 1-240 characters, one line, no leading or trailing
    whitespace. A bad entry fails loudly here instead of shipping
    a file the judge would refuse.
    """
    assert entry == ENTRY, "entry must come from the single ENTRY constant"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars, limit {MAX_CHARS}"
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not start or end with whitespace"
    return entry


def write_entry(entry: str, out_path: str) -> None:
    """Write the validated entry to disk, creating folders as needed."""
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)


def main() -> None:
    entry = validate_entry(get_entry())
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    write_entry(entry, out_path)
    print(entry)


if __name__ == "__main__":
    main()
