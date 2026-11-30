#!/usr/bin/env python3
"""Cat hotel review: one line, no mercy.

Stdlib only, deterministic, no network. Prints a single-line hotel
review written from the cat's point of view, and writes that same
line to entry.txt in the output directory the grader reads
($MAKEFUN_OUTPUT_DIR, default /output).
"""
import os
import sys


def review() -> str:
    return (
        "One star: the bed was warm until the human got into it, "
        "the minibar had no tuna, and housekeeping relocated my sunbeam "
        "without a written apology."
    )


def main() -> int:
    line = review()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
