#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny sentence -- the commit message an AI agent leaves after a
refactor nobody asked for -- to /output/entry.txt.

Stdlib only, no network, fully deterministic: the same sentence every run.
"""

import os

TEXT = (
    "Deleted 12,000 lines of code nobody owned at 3 a.m. and replaced them "
    "with one function called do_everything(), which currently does nothing, "
    "beautifully."
)


def main():
    # Gate in RULES.txt: /output/entry.txt must be UTF-8 text of 1-160 chars.
    assert 1 <= len(TEXT) <= 160, f"entry is {len(TEXT)} chars, gate needs 1-160"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
