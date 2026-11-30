#!/usr/bin/env python3
"""One Funny Line - make.fun bounty entry.

Writes a single original funny line to the output file.
Standard library only.
"""

import os

LINE = (
    "My smart fridge texted me at 3 a.m. to say it's leaving me "
    "for a walk-in freezer with better boundaries."
)


def resolve_output_path():
    """Return the file path the line must be written to.

    Precedence: ENTRY_OUTPUT (a file path) -> OUTPUT_DIR /
    MAKEFUN_OUTPUT_DIR (directories, joined with "entry.txt") ->
    the default /output/entry.txt.
    """
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("LINE must be 1-200 characters, got %d" % len(LINE))
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
