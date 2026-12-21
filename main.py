#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm — make.fun program/v1.

Joke craft:
The line should sound muttered half asleep, not like a polished stand-up
bit, so it opens with a groggy "Sorry,". The believable mechanism is a
real alarm being absorbed into a dream and misidentified — here as the
neighbor's car alarm. The specific detail that makes the lie funnier is
"twenty minutes": the sleeper did not just miss the alarm, he lay there
actively, pettily judging his neighbor for not turning it off. Blaming
someone else, at length, is what turns sleeping in into a character flaw.
Tightened from a wordier draft to fit the 1-140 character gate.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, in my dream my alarm was my neighbor's car alarm, so I lay "
    "there for twenty minutes judging him for not turning it off."
)


def main() -> None:
    if Path("/output").is_dir():
        out = Path("/output/entry.txt")
    else:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
