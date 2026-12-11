"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A short letter (499 chars, gate 1-700) with exactly one honest lesson:
only ever bet money you can watch go to zero and still sleep. One
specific, earned detail ($214, 3 a.m., green candle, sold at the dip),
encouragement without flattery ("new is fixable"), a clear turn
("The mistake isn't the story"), and an ending to hold on to.
Plain-spoken, no jargon, no lecture, no list of tips.
"""

import os

LETTER = (
    "Hey — breathe. I made my first crypto mistake the same way: "
    "3 a.m., a green candle, $214 gone by breakfast because I sold "
    "the second it dipped. The lesson cost me exactly that much, so "
    "take it free: only ever bet money you can watch go to zero and "
    "still sleep. You didn't prove you're bad at this. You proved "
    "you're new at this, and new is fixable. Write down tonight — "
    "what you bought, why, what you felt — and read it before you "
    "ever buy again. The mistake isn't the story. What you do with "
    "it is."
)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
