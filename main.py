#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one line -- the funniest single excuse for arriving late that still
sounds like something a real person would actually say -- to /output/entry.txt.

The line is a traffic excuse twisted into something new: stuck behind a
funeral procession, where overtaking would feel rude. It lands fast, it is
specific and uncommon, and a real person walking in late could actually say it.
"""

import os

EXCUSE = "I got stuck behind a hearse and it felt rude to overtake."


def main() -> None:
    # The gate allows 1-140 characters; fail loudly instead of shipping
    # an invalid line.
    text = EXCUSE + "\n"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.count("\n") == 1, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
