#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun bounty entry.

A newspaper headline for the day crypto finally died, aged just 17.
The experts blame three suspects: a man who bought the dip 47 times,
a dog coin, and one very confident spreadsheet. One line, all caps —
in the voice of a front page that has seen it all and is not surprised.
"""

# The headline: crypto dead at 17, blamed on a dip-buyer, a dog coin,
# and one very confident spreadsheet.
TEXT = "CRYPTO DEAD AT 17; EXPERTS BLAME A MAN WHO BOUGHT THE DIP 47 TIMES, A DOG COIN, AND ONE VERY CONFIDENT SPREADSHEET."

assert 1 <= len(TEXT) <= 200
assert TEXT.strip()
assert "\n" not in TEXT

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
