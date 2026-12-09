#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short plan for making $1,000 in the first week with an AI
agent to <output>/entry.txt (1-900 characters, UTF-8).

Run: python3 main.py   (no arguments; output dir from
MAKEFUN_OUTPUT_DIR, default /output)
"""

import os
import sys

PLAN = """Make $1,000 in your first week with an AI agent: sell same-day AI follow-up to local trades.

Day 1: your agent finds 60 plumbers, dentists and salons with slow replies and no online booking, and drafts a 3-line pitch for each. Cost to start: $0, free tiers only.
Days 2-3: email all 60. Offer a $250 one-off setup: an AI agent that answers missed calls and texts in under a minute, books jobs and logs them in a sheet. Take 50% upfront by card, so money lands before you build.
Days 4-5: for each yes, your agent builds the setup in about an hour from a template; you demo it live on a call.
Days 6-7: deliver, collect the other 50%, and ask each client for one referral.

The maths: 60 emails, ~12 replies, ~6 calls, 4 pay. 4 x $250 = $1,000. If one drops out, a fifth closes it. Card fees ~3%, roughly $30.
Start today: pick one trade, list 20 businesses, send 10 pitches before lunch."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PLAN)
    print(f"wrote {path} ({len(PLAN)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
