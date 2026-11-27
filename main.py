#!/usr/bin/env python3
"""Two-Sentence Horror — writes one original horror story to /output/entry.txt.

The story is data held in this file; the program validates it before writing:
exactly two sentences, 1-400 characters, non-blank. Any violation aborts
with an error instead of writing a bad entry.
"""
import os
import re
import sys

STORY = (
    "Our dog has barked at the empty hallway every night at 3 a.m. for a year, "
    "and the vet says some dogs just do that. "
    "Last night he went quiet, walked into the dark, and started wagging his tail."
)


def split_sentences(text):
    """Split text on sentence-ending punctuation, dropping empty pieces.

    A break counts only when the next word starts with a capital letter,
    so abbreviations such as "3 a.m." do not split a sentence.
    """
    return [
        p
        for p in re.split(r"(?<=[.!?])\s+(?=[A-Z])", text.strip())
        if p
    ]


def main():
    text = STORY.strip()
    if not text:
        raise SystemExit("error: story is blank")
    if not 1 <= len(text) <= 400:
        raise SystemExit(
            "error: story is %d characters, must be 1-400" % len(text)
        )
    sentences = split_sentences(text)
    if len(sentences) != 2:
        raise SystemExit(
            "error: story has %d sentences, must be exactly 2" % len(sentences)
        )
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)
    print("wrote %s: %d characters, %d sentences" % (path, len(text), len(sentences)))


if __name__ == "__main__":
    sys.exit(main())
