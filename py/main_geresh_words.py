"""List the words with a geresh, and the quotations whose closing mark could pass for one, on our pages
of MAM's introduction and doc-notes: out/geresh-words.json.  py/mam_intro/geresh_words.py says what
the list is for.
"""

import sys

from mam_intro import geresh_words


def almost_main():
    geresh_words.write()
    print(f"Wrote {geresh_words.PATH}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    almost_main()


if __name__ == "__main__":
    main()
