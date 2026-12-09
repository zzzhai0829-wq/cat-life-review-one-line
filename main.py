#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices -- make.fun entry.

Bounty: u-azazex-your-cat-s-one-line-review-of-your-life-101bca70

The program prints one line -- the review the cat would write about its
human's life choices, in the cat's own voice -- and writes exactly that
line (no trailing newline) to /output/entry.txt, the file the gate reads,
and to ./output/entry.txt beside this file.

Gate (from the kit's RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 199 characters, not only white space. The line below is 134
characters, one line, all printable text.

The line: the cat's verdict runs the human's whole life through feline
priorities -- naps (hours), deadlines (career), rent (money), the heart
(relationships), the tin the human still cannot open. The punch lands on
the last two words: the cat did not stay for love. It stayed for the
warm laptop.
(Revised after the first kit check: "heart to a human" -> "heart for a
human" — parallel "traded ... for ..." across all three trades.)
"""

import os

LINE = (
    "You traded naps for deadlines, weekends for rent, your heart for a "
    "human who can't open a tin \u2014 I stayed for the warm laptop, not you."
)


def main() -> None:
    print(LINE)
    data = LINE.encode("utf-8")
    here = os.path.dirname(os.path.abspath(__file__))
    targets = [
        "/output/entry.txt",
        os.path.join(here, "output", "entry.txt"),
    ]
    for path in targets:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
        # The grader reads outputs as another user: leave them world-readable.
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
