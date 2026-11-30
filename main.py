#!/usr/bin/env python3
"""Cat hotel review: one line, no mercy.

Stdlib only, deterministic, no network. Prints a single-line hotel
review written from the cat's point of view.
"""
import sys


def review() -> str:
    return (
        "One star: the bed was warm until the human got into it, "
        "the minibar had no tuna, and housekeeping relocated my sunbeam "
        "without a written apology."
    )


def main() -> int:
    print(review())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
