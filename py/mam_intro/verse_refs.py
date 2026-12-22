"""The English edition's references to verses, and the page that each one links to.

An English text file writes a reference as ``{{v|2 Kings 15:15}}``: a book's English name, a
chapter and a verse.  The link leads where the Hebrew's own does, to the verse on its chapter's
page of MAM on Hebrew Wikisource.
"""

import re

from mb_cmn import bib_locales as tbn
from mb_cmn import he_wikisource_url, hebrew_verse_numerals, mam_bknas_and_std_bknas

_BOOKS = {
    "2 Kings": tbn.BK_SND_KGS,
    "Jeremiah": tbn.BK_JEREM,
    "Amos": tbn.BK_AMOS,
    "Obadiah": tbn.BK_OVADIAH,
    "Jonah": tbn.BK_JONAH,
    "Micah": tbn.BK_MIKHAH,
    "Zephaniah": tbn.BK_TSEF,
    "Zechariah": tbn.BK_ZEKHAR,
    "Psalms": tbn.BK_PSALMS,
    "Song of Songs": tbn.BK_SONG,
    "Ecclesiastes": tbn.BK_QOHELET,
    "Lamentations": tbn.BK_LAMENT,
    "Esther": tbn.BK_ESTHER,
    "Daniel": tbn.BK_DANIEL,
    "Ezra": tbn.BK_EZRA,
    "Nehemiah": tbn.BK_NEXEM,
}
_REFERENCE_RE = re.compile(r"(?P<book>.+) (?P<chapter>[0-9]+):(?P<verse>[0-9]+)")


def href(reference):
    """The address of a verse, from its English reference."""
    match = _REFERENCE_RE.fullmatch(reference)
    if match is None or match["book"] not in _BOOKS:
        raise ValueError(f"not a reference to a verse: {reference!r}")
    book = mam_bknas_and_std_bknas.he_bk39_name(_BOOKS[match["book"]])
    chapter, verse = (
        hebrew_verse_numerals.INT_TO_STR_DIC[int(match[x])]
        for x in ("chapter", "verse")
    )
    page = f"{book} {chapter}/טעמים".replace(" ", "_")
    return he_wikisource_url.he_page_url(page, f"{chapter}_{verse}")
