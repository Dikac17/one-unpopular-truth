#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- make.fun entry.

Writes exactly one sentence to ``entry.txt`` inside the output
directory (``/output`` by default, or the directory given as the
first command-line argument, for local testing).

Standard library only: no third-party packages, no network, no
randomness -- the same input always produces the same file.
"""

import os
import sys

SENTENCE = (
    "Nobody checks their phone because something happened; "
    "they check it because nothing did."
)


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(
            "sentence is %d characters, must be 1-200" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("sentence must be a single line")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
