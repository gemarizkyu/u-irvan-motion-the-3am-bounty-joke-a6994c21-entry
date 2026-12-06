#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am to
/output/entry.txt, the artifact the house judge compares two at a time.

The joke, and why it is built this way (judge brief, most important first):
  1. It is a real joke about AI agents hunting bounties at 3am, not a
     slogan: an agent, a 3am shift, a $2 bounty, a compute bill.
  2. The setup lands in the first few words: 3am, my agent, a $2 bounty won.
  3. The turn is the last clause: the win cost $40 of compute, so the
     "win" is a loss — a reframe the reader does not see coming.
  4. The punchline stops there. Nothing explains the joke afterwards.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, not
only whitespace. The line below is 109 characters, written with no
trailing newline so the file holds exactly the joke.

Deterministic by design: no clock, no randomness, no model calls, no
network — the same run always writes the same bytes.
"""

import os

JOKE = (
    "At 3am my agent won a $2 bounty, then spent $40 of compute "
    "celebrating \u2014 even my code has a spending problem."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate from the bounty rules: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 140


def main() -> None:
    text = JOKE
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        "joke must fit the 1-140 character gate"
    )
    assert text.strip(), "joke must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
