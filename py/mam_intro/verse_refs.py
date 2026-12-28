"""The English edition's references to verses, and the page that each one links to.

An English text file writes a reference as ``{{v|Daniel 8:2}}``: a book's English name, a
chapter and a verse.  The link leads where the Hebrew's own does, to the verse on its chapter's
page of MAM on Hebrew Wikisource.

By Ben's decision of 2026-12-22 (doc/english-translation-decisions.md), the English shortens a
reference as the Hebrew does.  A second part says what the page shows: ``{{v|2 Kings
15:15|2 Kgs. 15:15}}`` for the Hebrew's מל"ב טו,טו, and ``{{v|Psalms 17:12|17:12}}`` where the
Hebrew, in the book's own list, gives only the chapter and the verse.  A reference's FORM is
"whole", "abbreviated" or "no book", and edition.py compares the two sides'.  Parentheses
around the chapter and the verse, as in Psalms (24:4), do not change the form, nor does the end
of a range, as in ``{{v|1 Kings 4:2|1 Kgs. 4:2–19}}``.
"""

import re

from mb_cmn import bib_locales as tbn
from mb_cmn import he_wikisource_url, hebrew_verse_numerals, mam_bknas_and_std_bknas
from mb_cmn import mam_json_verses, paths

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
_BOOKS_BY_ABBREVIATION = {short: book for book, short in _ABBREVIATIONS.items()}
_REFERENCE_RE = re.compile(r"(?P<book>.+) (?P<chapter>[0-9]+):(?P<verse>[0-9]+)")
_NAMES = sorted([*_BOOKS, *_BOOKS_BY_ABBREVIATION], key=len, reverse=True)
_IN_ENGLISH_RE = re.compile(
    rf"(?<![\w.:])(?:(?P<book>{'|'.join(map(re.escape, _NAMES))}) )?"
    r"(?P<chapter>[0-9]+):(?P<verse>[0-9]+)(?![0-9])"
)
_HE_LABEL_RE = re.compile(
    r"(?:(?P<book>.*[^ ]) )?\(?(?!פרק )[א-ת]{1,3}(?:, ?| )"
    "(?:[א-ת]{1,3}(?![א-ת])|[0-9]+)"
)
# Names of weekly portions that look like a chapter and a verse.
_NAMES_OF_PASSAGES = frozenset(["לך לך", "כי תשא", "כי תצא"])

HE_BOOKS = {mam_bknas_and_std_bknas.he_bk39_name(v): k for k, v in _BOOKS.items()}
# The short names that MAM's doc-notes give the books that they do not name whole.
HE_SHORT_BOOKS = {
    'שמ"א': "1 Samuel",
    'שמ"ב': "2 Samuel",
    'מל"א': "1 Kings",
    'מל"ב': "2 Kings",
    'דה"א': "1 Chronicles",
    'דה"ב': "2 Chronicles",
    'שה"ש': "Song of Songs",
    "בר'": "Genesis",
    "יש'": "Isaiah",
    "תה'": "Psalms",
}
# What a label gives for a book whole: its name, another spelling of it, or "the same".
_HE_WHOLE_BOOKS = frozenset([*HE_BOOKS, "ספר עזרא", "עבדיה", "ישיעהו", "שם"])
# A short name, which may stand in parentheses after a whole one.
_HE_SHORT_BOOK_RE = re.compile("(?:[א-ת ]+ \\()?[א-ת]{1,3}[\"״'׳][א-ת]?")
_HE_POINT_RE = re.compile("[\N{HEBREW POINT SHEVA}-\N{HEBREW POINT METEG}]")
# The name of a verse's own page on Hebrew Wikisource, such as בראשית כב כ, but not a chapter
# of a Midrash, such as קהלת רבה ז.
HE_VERSE_PAGE = f"(?:{'|'.join(HE_BOOKS)}) (?!רבה )[א-ת]{{1,3}} [א-ת]{{1,3}}"
# The books of which the introduction shows a whole verse: each one's file and name there.
_MAM_SIMPLE = {"Ezra": ("Ezra-Neh.json", "Ezra")}
_SOF_PASUQ = "\N{HEBREW PUNCTUATION SOF PASUQ}"


def en_reference(he_book, he_chapter, he_verse):
    """The English reference to a verse, from the Hebrew names of its parts."""
    numbers = (hebrew_verse_numerals.STR_TO_INT_DIC[x] for x in (he_chapter, he_verse))
    return f"{HE_BOOKS[he_book]} {':'.join(map(str, numbers))}"


def text_in_mam(reference):
    """A verse's text in MAM-simple, with its sof pasuq."""
    match = _match(reference)
    fname, name = _MAM_SIMPLE[match["book"]]
    place = int(match["chapter"]), int(match["verse"])
    path = paths.repo_root() / "MAM-simple/json-vtrad-mam" / fname
    (verse,) = mam_json_verses.get_verses_in_range(path, name, place, place)
    if verse["ketiv_indices"]:
        raise ValueError(f"a verse with a ketiv: {reference!r}")
    return " ".join(verse["words"]).removesuffix(_SOF_PASUQ) + _SOF_PASUQ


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
    """The form of an English link's label, which may have bold in it.  With no label, the
    link shows its reference."""
    match = _match(reference)
    shown = _without_range_end(_bare(shown), match)
    book, verse = match["book"], f"{match['chapter']}:{match['verse']}"
    if shown in ("", reference, f"{book} ({verse})"):
        return "whole"
    if shown in (verse, f"({verse})"):
        return "no book"
    short = _ABBREVIATIONS[book]
    unnumbered = book.lstrip("12 ")
    if shown in (
        f"{short} {verse}",
        f"{short} ({verse})",
        f"{unnumbered} ({short} {verse})",
    ):
        return "abbreviated"
    raise ValueError(f"not a way to show {reference!r}: {shown!r}")


def in_english(text):
    """The references to verses in some English that marks none of them, as a doc-note's
    English does not, in order: (book or None, form, chapter, verse).  A name that is no
    shorter for being abbreviated, such as Ruth, counts as whole."""
    return [reference for _start, reference in places_in_english(text)]


def places_in_english(text):
    """The references that in_english finds, each after the place where it starts."""
    for match in _IN_ENGLISH_RE.finditer(text):
        name = match["book"]
        form = (
            "no book" if name is None else "whole" if name in _BOOKS else "abbreviated"
        )
        book = name if name in _BOOKS else _BOOKS_BY_ABBREVIATION.get(name)
        yield match.start(), (book, form, int(match["chapter"]), int(match["verse"]))


def _without_range_end(shown, match):
    """A label that may show several verses, such as 1 Kgs. 4:2–19, as if it showed only the
    first of them, to which its link leads."""
    end = re.search(r"(?<=[0-9])–(?:([0-9]+):)?([0-9]+)(?=\)*$)", shown)
    if end is None:
        return shown
    start = int(match["chapter"]), int(match["verse"])
    if (int(end[1] or start[0]), int(end[2])) <= start:
        raise ValueError(f"a range of verses that ends before it begins: {shown!r}")
    return shown[: end.start()] + shown[end.end() :]


def he_form(label_text):
    """The form of a Hebrew link's label, such as מל"ב טו,טו or יז,יב, or None for a label that
    is no reference to a verse, such as the name of a weekly portion."""
    label_text = _bare(label_text)
    match = _HE_LABEL_RE.match(label_text)
    if match is None or label_text in _NAMES_OF_PASSAGES:
        return None
    if match["book"] is None:
        return "no book"
    if _HE_POINT_RE.sub("", match["book"]) in _HE_WHOLE_BOOKS:
        return "whole"
    return "abbreviated" if _HE_SHORT_BOOK_RE.fullmatch(match["book"]) else None


def _bare(label_text):
    """A label without its bold and without parentheses around the whole of it."""
    label_text = label_text.replace("'''", "")
    match = re.fullmatch(r"\(([^()]+)\)", label_text)
    return match[1] if match and " " in match[1] else label_text


def _match(reference):
    match = _REFERENCE_RE.fullmatch(reference)
    if match is None or match["book"] not in _BOOKS:
        raise ValueError(f"not a reference to a verse: {reference!r}")
    return match
