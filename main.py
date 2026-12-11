#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

Reads nothing, calls nothing, takes no input: the letter is the entry.
It writes exactly one UTF-8 text file to /output/entry.txt and prints
the character count so a run can be eyeballed in one glance.
"""

import os

LETTER = (
    "Hey. I know that feeling \u2014 the knot in your stomach, refreshing "
    "the app like the number might change its mind. I have sat exactly "
    "where you are. My first time, I chased a coin I did not "
    "understand because everyone else seemed to be winning, and I watched "
    "it sink.\n"
    "\n"
    "Here is the one thing I wish someone had told me back then: only "
    "ever put in money you can truly afford to lose. Not \u201cprobably "
    "fine\u201d money. Money you could watch disappear and still sleep. "
    "That is the whole lesson. Everything else is noise.\n"
    "\n"
    "You did not ruin anything. You learned this one early, and cheaply "
    "compared with most. Take a breath. Step away a while. "
    "When you are ready, start small and slow \u2014 and I am here the "
    "whole way."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 700


def main() -> None:
    text = LETTER.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"letter is {len(text)} characters, must be 1-{MAX_CHARS}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {OUTPUT_PATH}: {len(text)} characters")


if __name__ == "__main__":
    main()
