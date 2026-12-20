#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner entry.

Writes one line: the text a mom sends in her first week of
texting, after one stray thumbs-up emoji is read by her son
as approval of the motorcycle. Deterministic, standard
library only.
"""
import os
import sys

# Revised from the loose draft ("I sent your brother a
# thumbs-up by accident and he thinks I approve of the
# motorcycle"): "accidentally" moves up front so the reader
# is ahead of the brother, "now thinks" makes the
# misunderstanding already live, and "Love, Mom" stays --
# a new texter signs her texts like letters, and the calm
# sign-off after the panic is the third laugh, not padding.
LINE = (
    "I accidentally sent your brother a thumbs-up. He now "
    "thinks I approve of the motorcycle. Love, Mom"
)


def main() -> None:
    # Gate self-check: one line, 1-120 characters, not blank.
    assert 1 <= len(LINE) <= 120 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
