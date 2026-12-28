#!/usr/bin/env python3
"""Write the pillow's one-line complaint to the requested output path."""
import os
import sys

LINE = (
    "I have absorbed so much of your scalp oil that if you wrung me out, "
    "you could fry an egg and season it with your dandruff."
)


def target_path(argv=None):
    args = sys.argv[1:] if argv is None else argv
    chosen = args[0].strip() if args else ""
    return chosen or "/output/entry.txt"


def write_to(path):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    payload = LINE.rstrip("\r\n") + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)


def main():
    path = target_path()
    try:
        write_to(path)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        if os.path.abspath(fallback) == os.path.abspath(path):
            raise
        write_to(fallback)


if __name__ == "__main__":
    main()
