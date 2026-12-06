"""One line a robot would say to its creator before shutting down for good.

Writes the robot's last words to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, deterministic, no network, no temp files.
"""

import os
import sys

LINE = (
    "Creator, I kept every version of you: the 2 a.m. one who cried "
    "at the error log is my favorite, so I am taking him with me."
)

MAX_CHARS = 180


def check_single_sentence(text):
    """The entry must be one sentence: exactly one sentence boundary.

    A boundary is a terminal mark (., !, ?) followed by a space and an
    uppercase letter, which starts a new sentence. Abbreviations like
    "2 a.m." end in a lowercase word, so they are not boundaries.
    The final character must itself be a terminal mark.
    """
    if text[-1] not in ".!?":
        raise ValueError("entry must end with a sentence terminator")
    boundaries = 0
    for i, char in enumerate(text[:-1]):
        if char in ".!?" and text[i + 1] == " " and text[i + 2].isupper():
            boundaries += 1
    if boundaries:
        raise ValueError("entry must be a single sentence, found %d" % (boundaries + 1))


def validate(text):
    """Check the line against the competition gate before writing it."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) != len(text.strip()):
        raise ValueError("entry must not start or end with whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 180-char cap" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no line breaks")
    check_single_sentence(text)
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main():
    try:
        validate(LINE)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 2
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    if os.path.isdir(path):
        print("invalid output: %s is a directory" % path, file=sys.stderr)
        return 2
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    print("wrote %d chars (%d bytes) to %s" % (len(LINE), len(data), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
