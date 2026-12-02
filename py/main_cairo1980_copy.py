"""Copy the Cairo 1980 trial's one-page reader and comparison from MAM-private into gh-pages/cairo1980/.

A hand-run program: Ben deploys the copy only occasionally, while the trial's work goes on in
MAM-private.  The copy shows one of the trial's ten printed pages, page 13, by Ben's request
and answer of 2026-12-02.  ``cairo1980_copy/copy_trial.py`` says what it copies, what it
changes and what it refuses.  Fetch the MAM-private clone beside this checkout first, then
run from the repository root:

    ./.venv/Scripts/python.exe py/main_cairo1980_copy.py

    ./.venv/Scripts/python.exe py/main_cairo1980_copy.py --check

``--rev`` names the MAM-private commit to copy; it defaults to the clone's ``origin/main``.
"""

import argparse
import sys

from cairo1980_copy import copy_trial


def main():
    """Copy the trial's pages, or with --check compare the copy with them."""
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = argparse.ArgumentParser(
        description=(
            "Copy the Cairo 1980 trial's one-page reader and comparison into gh-pages."
        )
    )
    parser.add_argument(
        "--rev",
        default="origin/main",
        help="the MAM-private commit to copy, which must be on origin/main",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="write nothing; fail if gh-pages/cairo1980/ differs from a copy",
    )
    args = parser.parse_args()
    sys.exit(copy_trial.run(rev=args.rev, check=args.check))


if __name__ == "__main__":
    main()
