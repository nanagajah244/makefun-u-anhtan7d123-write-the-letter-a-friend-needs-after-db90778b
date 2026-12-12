#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one short letter to a friend after their first crypto mistake."""

import os

LETTER = (
    "Hey. I know that sick feeling in your stomach right now \u2014 replaying it, "
    "wanting to pretend it never happened. I've sat there too, feeling stupid "
    "for trusting the excitement instead of my gut.\n\n"
    "The one thing I wish someone had told me then: only put in money you "
    "can afford to lose, money you won't need back this month. That's it. It's "
    "not a rule for experts \u2014 it's a line that keeps one bad day from "
    "turning into a bad month.\n\n"
    "This doesn't make you foolish, and it doesn't mean you're done. It means you "
    "learned something real, the hard way. You're still here, and you get to go "
    "slower next time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
