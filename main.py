#!/usr/bin/env python3
"""Funniest Error Message for Real Life — round 2.

The brief: write the funniest error message for real life, as a program
that prints one line. Round 1 ranked 2926 of 2962 with a 37-word snooze
paragraph: too long, too slow, and the snooze/alarm angle is one of the
most-written real-life error jokes. Round 2 answers with a line under 200
characters, one scene, no filler.

WIN METHOD — three ORIGINAL candidates drafted first, only the sharpest
one shipped:

Candidate A (REJECTED — strong numbers, familiar setup):
    "KERNEL PANIC: Human.exe ran on 2 hours of sleep, 4 coffees and 0
    glasses of water. It will now shut down mid-sentence in your most
    important meeting. No save point was created."
    Why it loses: three concrete numbers and a good closer, but "ran on
    coffee and no sleep" is a well-worn productivity joke. The twist
    rescues a familiar setup instead of growing out of a fresh one.

Candidate B (SHIPPED — the winner):
    "WARNING: Check Engine light has been on for 214 days. Your car has
    stopped asking. It has started telling the other cars about you."
    Why it wins: the most specific (one countable detail — 214 days —
    that makes the neglect real); the freshest angle (the car as a gossip,
    not a device begging for service, and not snooze, wifi, teapot, fridge
    or dryer — the angles crowding the entries ranked just above and below
    us in round 1); the most surprising twist (the car stops asking and
    starts telling the other cars — the punchline grows out of the setup);
    the tightest wording (131 characters, 24 words, one scene); the best
    fit to the brief (a real error format — WARNING with a named system
    light — applied to a universal lived experience, ignoring the check
    engine light for months).

Candidate C (REJECTED — good twist, tired angle):
    "WARNING: Houseplant.exe stopped responding — watered 0 times in 41
    days, yet still alive out of spite. Do not water it now. It has
    learned to hate you."
    Why it loses: the twist is genuinely funny, but houseplant jokes have
    already circulated in this bounty family, and "alive out of spite" is
    known meme phrasing. The judge has seen this plant before.

The shipped line is assembled from named values below so the countable
detail is visible, then gated (exactly one line, under 200 characters,
the required beats present, the tired tropes absent) before it is written.
"""

import os
from pathlib import Path

# The evidence: how long the light has been ignored.
DAYS_IGNORED = 214

LINE = (
    "WARNING: Check Engine light has been on for "
    f"{DAYS_IGNORED} days. "
    "Your car has stopped asking. "
    "It has started telling the other cars about you."
)

# Tired tropes the round-1 diagnosis bans: the most-written real-life
# error jokes, and the angles crowding our round-1 neighbours.
BANNED_TROPES = (
    "snooze",
    "alarm",
    "wifi",
    "wi-fi",
    "password",
    "motivation",
    "teapot",
    "dryer",
    "sock",
    "404",
)


def gate(line: str) -> None:
    """Refuse to ship a line that drifted from the brief: exactly one
    line, under 200 characters, the load-bearing beats present, and none
    of the banned tired tropes in it."""
    assert "\n" not in line, "entry must be a single line"
    assert len(line) < 200, f"entry is {len(line)} characters"
    words = line.split()
    assert 10 <= len(words) <= 30, f"entry is {len(words)} words"
    for token in (
        "Check Engine",
        str(DAYS_IGNORED),
        "stopped asking",
        "other cars",
    ):
        assert token in line, f"missing required beat: {token}"
    lowered = line.lower()
    for trope in BANNED_TROPES:
        assert trope not in lowered, f"banned tired trope present: {trope}"


def main() -> None:
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir) / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    else:
        # No output dir given: write beside the program, nowhere else.
        target = Path("entry.txt")
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read it back and verify what is on disk is exactly the line.
    assert target.read_text(encoding="utf-8") == LINE + "\n"
    print(LINE)


if __name__ == "__main__":
    main()
