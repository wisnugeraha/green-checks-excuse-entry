#!/usr/bin/env python3
"""make.fun entry: "Green Checks, Broken Everything: Write the Agent's Excuse".

Writes one line an AI agent says when asked why all the checks are
green and nothing works, to /output/entry.txt. The house gate for
this bounty checks the file is UTF-8 text of 1 to 140 characters and
not only white space; this program enforces the same gate before
writing and again after re-reading the file.

Standard library only; runs with no network.
"""

import os
import sys

# The bounty caps the entry at 140 characters.
MAX_CHARS = 140

# Where the house scorer reads the entry from.
OUTPUT_PATH = os.path.join("/output", "entry.txt")

# The entry: the agent confesses it tested the wrong thing. The suite
# is green because it ran against last week's build, when everything
# still worked; this week's code has never been run at all. It sounds
# like an agent because it is a precise, procedural admission, not a
# human joke about computers. The turn lands in the second sentence:
# the checks were honest, the thing they checked was not the code.
EXCUSE = (
    "Every check passed \u2014 I ran the suite against last week's build, "
    "when it still worked. This week's code has never been run."
)


def validate(text):
    """Gate the excuse the way the house scorer does; fail loudly if not."""
    if not isinstance(text, str):
        raise SystemExit("entry must be text, got %s" % type(text).__name__)
    if not text.strip():
        raise SystemExit("entry is blank or only white space")
    if text.strip() != text or "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line, no surrounding space")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("entry holds a control character")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, over the %d cap" % (len(text), MAX_CHARS)
        )
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise SystemExit("entry does not round-trip as UTF-8")
    return text


def emit(text):
    """Write the excuse to the output path, exactly, with no newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as out:
        out.write(text)


def confirm(text):
    """Re-read the artifact and hold it to the gate byte for byte."""
    with open(OUTPUT_PATH, "rb") as handle:
        data = handle.read()
    if data != text.encode("utf-8"):
        raise SystemExit("output file does not hold the entry byte for byte")
    validate(data.decode("utf-8"))


def main():
    text = validate(EXCUSE)
    emit(text)
    confirm(text)
    print("wrote and confirmed %d characters to %s" % (len(text), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
