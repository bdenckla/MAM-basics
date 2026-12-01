"""Copy a Psalms extract of the BHLA reader from MAM-private into gh-pages/bhla/, as a teaser.

The BHLA reader compares Appendix A of Dotan's Biblia Hebraica Leningradensia with BHL's
body, with MAM and with the UXLC. Its work continues in MAM-private; this repository
publishes only an occasional extract of it. Ben asked for the extract on 2026-12-01:

    Similarly please start a session that will create a Psalms extract of the Dotan BHLA
    word as a public "teaser" in MAM-basics/gh-pages.

"Similarly" refers to his request, in the message before, about the Cairo Codex trial:
"work will continue here in MAM-private, i.e. we will only occasionally deply to
MAM-basics." So a change to the reader in MAM-private does not oblige a rerun of this
program, and gh-pages/bhla/ may lag the reader.

This is a hand-run generator, not run by the mega, and it reads MAM-private every time it
runs. ``bhla_teaser.extract`` says what it copies and what it checks.

Usage, from the repository root:
    ./.venv/Scripts/python.exe py/main_bhla_teaser.py
        Rewrite gh-pages/bhla/ from the reader's checked pages in MAM-private.
    ./.venv/Scripts/python.exe py/main_bhla_teaser.py --check
        Compare gh-pages/bhla/ with what the reader's pages would give, writing nothing.
"""

import argparse
import sys

from bhla_teaser import extract


def build_parser():
    """Return the argument parser, buildable without running the program."""
    parser = argparse.ArgumentParser(
        description="Copy a Psalms extract of MAM-private's BHLA reader into gh-pages/bhla/."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="compare gh-pages/bhla/ with the extract, writing nothing",
    )
    return parser


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    args = build_parser().parse_args()
    for line in extract.run(check=args.check):
        print(line)


if __name__ == "__main__":
    main()
