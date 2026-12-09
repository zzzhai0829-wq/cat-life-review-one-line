#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices -- make.fun entry.

Bounty: u-azazex-your-cat-s-one-line-review-of-your-life-101bca70

The program prints one line -- the review the cat would write about its
human's life choices, in the cat's own voice -- and writes exactly that
line (no trailing newline) to /output/entry.txt, the file the gate reads,
and, best effort, to ./output/entry.txt beside this file. The copy beside
this file is only a local convenience: in the grader the repository is
read-only (/bot), so a failure there must never fail the run.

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


def write_entry(path, data) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    # The grader reads outputs as another user: leave them world-readable.
    os.chmod(path, 0o644)


def main() -> None:
    print(LINE)
    data = LINE.encode("utf-8")
    here = os.path.dirname(os.path.abspath(__file__))
    # The graded file first: /output is the sandbox's writable mount.
    write_entry("/output/entry.txt", data)
    # Local copy beside this file, best effort only: in the grader the
    # repository is read-only (/bot), so makedirs/open here raises
    # PermissionError — swallow it, the graded file is already written.
    # (Fixed after the first submission was rejected server-side on
    # run_completes: the unguarded second write exited 1 in the sandbox.)
    try:
        write_entry(os.path.join(here, "output", "entry.txt"), data)
    except OSError:
        pass


if __name__ == "__main__":
    main()
