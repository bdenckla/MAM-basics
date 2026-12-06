"""Check MAM's aliyot against hebcal's weekly Torah readings, on demand.

Compares where MAM starts each aliyah, maftir and weekday (Monday and Thursday) reading of
the Torah, as MAM-parsed/plus/ records it, with where hebcal's leyning data starts it, and
prints every difference with its kind: a difference only of verse numbering, a question
put to Avi, or new.  It exits 1 if anything is new.  ``aliyot_hebcal.compare``'s
docstring describes the comparison and its two lists.

Each run fetches hebcal's file, ``src/aliyot.json`` of github.com/hebcal/hebcal-leyning at
release v10.1.1, from raw.githubusercontent.com through ``mb_cmn.polite_download``,
obeying robots.txt; nothing of hebcal's is stored in this repository.  The check writes
nothing.

Why on demand: Avi corrected the maftir of Bechukotai from Leviticus 27:31 to 27:32 on
2026-12-06, and Ben asked for this check that day, deciding "1C vendor nothing; only run
the check on demand; if I accepted a proposal for a regular check, I did not mean to. This
is likely the only difference/mistake we will ever uncover; these are not evolving (or not
expected-to-evolve) data".  So neither the mega nor the test suite runs it, as
``NOT_IN_MEGA`` in ``py/tests/test_mega_coverage.py`` records.

From the clone's root:

    ./.venv/Scripts/python.exe py/main_aliyot_hebcal.py
"""

import argparse
import sys

from aliyot_hebcal import compare, hebcal, mam_labels
from mb_cmn import paths


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    ).parse_args()
    verses, labels = mam_labels.read_labels(paths.require_mam_parsed_plus_dir())
    singles, combined = hebcal.parse(hebcal.fetch())
    result = compare.compare(singles, combined, verses, labels)
    print(compare.render(result))
    sys.exit(0 if result.passed else 1)


if __name__ == "__main__":
    main()
