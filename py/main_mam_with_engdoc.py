"""
Generate the edition MAM with English doc-notes, gh-pages/MAM-with-engdoc/: MAM-with-doc's pages,
with the English of MAM-doc-notes-en/ in place of the Hebrew doc-notes. A book has its page there
once it is finished. A full run also writes the edition's index and stylesheet, and
out/doc-notes-en-behind.json, the list of the doc-parts that have no English: those whose Hebrew has
changed since they were translated, and those that the data marks as untranslated.
"""

import sys

from doc_notes_en import edition
from mb_cmn import bib_locales as tbn
from mb_misc import my_utils_for_mainish as my_utils_fm


def almost_main(bkids=None):
    """Create MAM's HTML edition with English doc-notes."""
    edition.write(tbn.ALL_BK39_IDS if bkids is None else bkids)


def main():
    """Create MAM's HTML edition with English doc-notes."""
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    almost_main(my_utils_fm.get_bk39_tuple_from_argparse())


if __name__ == "__main__":
    main()
