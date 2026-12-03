#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- make.fun entry.

Writes exactly one sentence to ``entry.txt`` inside the output
directory (``/output`` by default, or the directory given as the
first command-line argument, or the ``OUTPUT_DIR`` environment
variable, for local testing).

Standard library only: no third-party packages, no network, no
randomness -- the same input always produces the same file.
"""

import os
import sys

SENTENCE = (
    "Nobody checks their phone because something happened; "
    "they check it because nothing did."
)


def resolve_out_dir(argv):
    """Pick the output directory: CLI argument wins, then the
    ``OUTPUT_DIR`` environment variable, then the default."""
    if len(argv) > 1:
        return argv[1]
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def verify_entry(path, expected_text):
    """Read back the written file and assert every gate condition:
    valid UTF-8, 1-200 characters, not whitespace-only, exactly one
    line, and ending with exactly one newline. Returns the file's
    content on success; exits non-zero with a clear message on any
    failure."""
    try:
        with open(path, "r", encoding="utf-8", newline="") as f:
            content = f.read()
    except (OSError, UnicodeDecodeError) as exc:
        raise SystemExit(
            "error: could not read back %s for verification: %s"
            % (path, exc)
        )
    if content != expected_text + "\n":
        raise SystemExit(
            "error: verification failed for %s -- file content does "
            "not match the expected single sentence plus one newline"
            % path
        )
    body = content[:-1]
    if not 1 <= len(body) <= 200:
        raise SystemExit(
            "error: verification failed for %s -- sentence is %d "
            "characters, must be 1-200" % (path, len(body))
        )
    if not body.strip():
        raise SystemExit(
            "error: verification failed for %s -- sentence is "
            "whitespace-only" % path
        )
    if "\n" in body or "\r" in body:
        raise SystemExit(
            "error: verification failed for %s -- entry is not a "
            "single line" % path
        )
    if content.endswith("\n\n") or not content.endswith("\n"):
        raise SystemExit(
            "error: verification failed for %s -- entry must end "
            "with exactly one newline" % path
        )
    return content


def main(argv):
    out_dir = resolve_out_dir(argv)
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(
            "sentence is %d characters, must be 1-200" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("sentence must be a single line")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    except OSError as exc:
        raise SystemExit(
            "error: could not write entry to %s: %s" % (out_dir, exc)
        )
    verify_entry(path, text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
