"""Dinner Table Argument Line V3.

Writes one sharp, funny sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

The angle: the fake-polite last-slice grab. Someone reaches for the
final piece while performing the ritual question -- "does anyone want
this" -- as if they were offering it away. The line calls the bluff
out loud: they are not asking, they are announcing. It is a concrete
moment (the hand moving toward the last slice), a specific social
mechanism (politeness as cover for taking), and a scene every table
recognises instantly. Nothing in V1 (secret recipes) or V2 (gravy
boat) touches this moment.
"""

import os

LINE = (
    "The person who reaches for the last slice while saying "
    "'does anyone want this' is not asking, they are announcing."
)

MAX_CHARS = 180
MAX_WORDS = 25


class GateError(ValueError):
    """Raised when the line would fail the competition gate."""


def _checks(text):
    """Yield (ok, reason) pairs for every gate rule."""
    yield (bool(text), "line is empty")
    yield (len(text) <= MAX_CHARS, "line over 180 characters")
    yield (len(text.split()) <= MAX_WORDS, "line over 25 words")
    yield ("\n" not in text and "\r" not in text, "line must be a single line")
    yield (text.endswith(".") and text.count(".") == 1,
           "line must be exactly one sentence ending in a period")
    yield ("!" not in text and "?" not in text,
           "line must carry no other sentence marks")


def validate(line):
    """Collapse whitespace, then enforce every gate rule."""
    text = " ".join(line.split())
    for ok, reason in _checks(text):
        if not ok:
            raise GateError(reason)
    return text


def emit(text):
    """Write the entry exactly as bytes, readable by the collector."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != text:
        raise GateError("written entry does not match validated line")


def main():
    emit(validate(LINE))


if __name__ == "__main__":
    main()
