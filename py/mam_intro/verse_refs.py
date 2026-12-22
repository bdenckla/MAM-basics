"""The English edition's references to verses, and the page that each one links to.

An English text file writes a reference as ``{{v|Daniel 8:2}}``: a book's English name, a
chapter and a verse.  The link leads where the Hebrew's own does, to the verse on its chapter's
page of MAM on Hebrew Wikisource.

By Ben's decision of 2026-12-22 (doc/english-translation-decisions.md), the English shortens a
reference as the Hebrew does.  A second part says what the page shows: ``{{v|2 Kings
15:15|2 Kgs. 15:15}}`` for the Hebrew's מל"ב טו,טו, and ``{{v|Psalms 17:12|17:12}}`` where the
Hebrew, in the book's own list, gives only the chapter and the verse.  A reference's FORM is
"whole", "abbreviated" or "no book", and edition.py compares the two sides'.  Parentheses
around the chapter and the verse, as in Psalms (24:4), do not change the form.
"""

import re

from mb_cmn import bib_locales as tbn
from mb_cmn import he_wikisource_url, hebrew_verse_numerals, mam_bknas_and_std_bknas

_BOOKS = {
    "Genesis": tbn.BK_GENESIS,
    "Exodus": tbn.BK_EXODUS,
    "Leviticus": tbn.BK_LEVIT,
    "Numbers": tbn.BK_NUMBERS,
    "Deuteronomy": tbn.BK_DEUTER,
    "Joshua": tbn.BK_JOSHUA,
    "Judges": tbn.BK_JUDGES,
    "1 Samuel": tbn.BK_FST_SAM,
    "2 Samuel": tbn.BK_SND_SAM,
    "1 Kings": tbn.BK_FST_KGS,
    "2 Kings": tbn.BK_SND_KGS,
    "Isaiah": tbn.BK_ISAIAH,
    "Jeremiah": tbn.BK_JEREM,
    "Ezekiel": tbn.BK_EZEKIEL,
    "Hosea": tbn.BK_HOSHEA,
    "Joel": tbn.BK_JOEL,
    "Amos": tbn.BK_AMOS,
    "Obadiah": tbn.BK_OVADIAH,
    "Jonah": tbn.BK_JONAH,
    "Micah": tbn.BK_MIKHAH,
    "Nahum": tbn.BK_NAXUM,
    "Habakkuk": tbn.BK_XABA,
    "Zephaniah": tbn.BK_TSEF,
    "Haggai": tbn.BK_XAGGAI,
    "Zechariah": tbn.BK_ZEKHAR,
    "Malachi": tbn.BK_MALAKHI,
    "Psalms": tbn.BK_PSALMS,
    "Proverbs": tbn.BK_PROV,
    "Job": tbn.BK_JOB,
    "Song of Songs": tbn.BK_SONG,
    "Ruth": tbn.BK_RUTH,
    "Lamentations": tbn.BK_LAMENT,
    "Ecclesiastes": tbn.BK_QOHELET,
    "Esther": tbn.BK_ESTHER,
    "Daniel": tbn.BK_DANIEL,
    "Ezra": tbn.BK_EZRA,
    "Nehemiah": tbn.BK_NEXEM,
    "1 Chronicles": tbn.BK_FST_CHR,
    "2 Chronicles": tbn.BK_SND_CHR,
}
# Each book as the site's prose abbreviates it: the OSIS abbreviation, with a space after a
# numeral, and with a period where it cuts the name short (accgram's ref_abbrev), except that
# the Song of Songs has none.
_ABBREVIATIONS = {
    "Genesis": "Gen.",
    "Exodus": "Exod.",
    "Leviticus": "Lev.",
    "Numbers": "Num.",
    "Deuteronomy": "Deut.",
    "Joshua": "Josh.",
    "Judges": "Judg.",
    "1 Samuel": "1 Sam.",
    "2 Samuel": "2 Sam.",
    "1 Kings": "1 Kgs.",
    "2 Kings": "2 Kgs.",
    "Isaiah": "Isa.",
    "Jeremiah": "Jer.",
    "Ezekiel": "Ezek.",
    "Hosea": "Hos.",
    "Joel": "Joel",
    "Amos": "Amos",
    "Obadiah": "Obad.",
    "Jonah": "Jonah",
    "Micah": "Mic.",
    "Nahum": "Nah.",
    "Habakkuk": "Hab.",
    "Zephaniah": "Zeph.",
    "Haggai": "Hag.",
    "Zechariah": "Zech.",
    "Malachi": "Mal.",
    "Psalms": "Ps.",
    "Proverbs": "Prov.",
    "Job": "Job",
    "Song of Songs": "Song",
    "Ruth": "Ruth",
    "Lamentations": "Lam.",
    "Ecclesiastes": "Eccl.",
    "Esther": "Esth.",
    "Daniel": "Dan.",
    "Ezra": "Ezra",
    "Nehemiah": "Neh.",
    "1 Chronicles": "1 Chr.",
    "2 Chronicles": "2 Chr.",
}
_REFERENCE_RE = re.compile(r"(?P<book>.+) (?P<chapter>[0-9]+):(?P<verse>[0-9]+)")
_HE_LABEL_RE = re.compile(
    r"(?:(?P<book>.*[^ ]) )?\(?[א-ת]{1,3}(?:, ?| )[א-ת]{1,3}(?![א-ת])"
)
# Names of weekly portions and of another passage that look like a chapter and a verse.
_NAMES_OF_PASSAGES = frozenset(["לך לך", "כי תשא", "כי תצא", "עשרת בני המן"])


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
    if shown in ("", reference, f"{book} ({verse})"):
        return "whole"
    if shown in (verse, f"({verse})"):
        return "no book"
    short = _ABBREVIATIONS[book]
    if shown in (f"{short} {verse}", f"{short} ({verse})"):
        return "abbreviated"
    raise ValueError(f"not a way to show {reference!r}: {shown!r}")


def he_form(label_text):
    """The form of a Hebrew link's label, such as מל"ב טו,טו or יז,יב, or None for a label that
    is no reference to a verse, such as the name of a weekly portion."""
    match = _HE_LABEL_RE.match(label_text)
    if match is None or label_text in _NAMES_OF_PASSAGES:
        return None
    if match["book"] is None:
        return "no book"
    return "abbreviated" if re.search("[\"״'׳]", match["book"]) else "whole"


def _match(reference):
    match = _REFERENCE_RE.fullmatch(reference)
    if match is None or match["book"] not in _BOOKS:
        raise ValueError(f"not a reference to a verse: {reference!r}")
    return match
