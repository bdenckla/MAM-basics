"""The English edition's references to verses, and the page that each one links to.

An English text file writes a reference as ``{{v|Daniel 8:2}}``: a book's English name, a
chapter and a verse.  The link leads where the Hebrew's own does, to the verse on its chapter's
page of MAM on Hebrew Wikisource.

By Ben's decision of 2026-12-22 (doc/english-translation-decisions.md), the English shortens a
reference as the Hebrew does.  A second part says what the page shows: ``{{v|2 Kings
15:15|2 Kgs. 15:15}}`` for the Hebrew's מל"ב טו,טו, and ``{{v|Psalms 17:12|17:12}}`` where the
Hebrew, in the book's own list, gives only the chapter and the verse.  A reference's FORM is
"whole", "abbreviated" or "no book", and edition.py compares the two sides'.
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
# The books that the Hebrew abbreviates, each as the site's prose abbreviates it: the OSIS
# abbreviation, with a space after a numeral and a period (accgram's ref_abbrev).
_ABBREVIATIONS = {
    "2 Kings": "2 Kgs.",  # מל"ב
    "Song of Songs": "Song",  # שה"ש
}
_REFERENCE_RE = re.compile(r"(?P<book>.+) (?P<chapter>[0-9]+):(?P<verse>[0-9]+)")
_HE_LABEL_RE = re.compile(
    r"(?:(?P<book>.*[^ ]) )?[א-ת]{1,3}(?:, ?| )[א-ת]{1,3}(?![א-ת])"
)


def href(reference):
    """The address of a verse, from its English reference."""
    match = _match(reference)
    book = mam_bknas_and_std_bknas.he_bk39_name(_BOOKS[match["book"]])
    chapter, verse = (
        hebrew_verse_numerals.INT_TO_STR_DIC[int(match[x])]
        for x in ("chapter", "verse")
    )
    page = f"{book} {chapter}/טעמים".replace(" ", "_")
    return he_wikisource_url.he_page_url(page, f"{chapter}_{verse}")


def label(reference, shown):
    """What a link to a verse shows, which must be its reference, whole or shortened."""
    en_form(reference, shown)
    return shown


def en_form(reference, shown=""):
    """The form of an English link's label.  With no label, the link shows its reference."""
    match = _match(reference)
    book, verse = match["book"], f"{match['chapter']}:{match['verse']}"
    if shown in ("", reference):
        return "whole"
    if shown == verse:
        return "no book"
    if book in _ABBREVIATIONS and shown == f"{_ABBREVIATIONS[book]} {verse}":
        return "abbreviated"
    raise ValueError(f"not a way to show {reference!r}: {shown!r}")


def he_form(label_text):
    """The form of a Hebrew link's label, such as מל"ב טו,טו or יז,יב."""
    match = _HE_LABEL_RE.match(label_text)
    if match is None:
        raise ValueError(f"not a label of a verse: {label_text!r}")
    if match["book"] is None:
        return "no book"
    return "abbreviated" if re.search('["״]', match["book"]) else "whole"


def _match(reference):
    match = _REFERENCE_RE.fullmatch(reference)
    if match is None or match["book"] not in _BOOKS:
        raise ValueError(f"not a reference to a verse: {reference!r}")
    return match
