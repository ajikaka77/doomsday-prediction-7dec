#!/usr/bin/env python3
"""Writes the doomsday prediction entry to entry.txt."""
import os
import sys

LINE = (
    "22 March 2031: my washing machine's '1 minute remaining' "
    "timer finally hits zero. The world survives everything else, "
    "but not that estimate."
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.realpath(__file__))


def main() -> None:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
    sys.exit(0)
