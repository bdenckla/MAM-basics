"""The verses that a line of text names, in the wikitext of MAM's Introduction or in a draft.

A line names a verse in any of these ways:

1. the address of the verse on its chapter's page of MAM, such as נחמיה ט/טעמים#ט ה;
2. its book, chapter and verse in Hebrew, such as נחמיה ט,ה or מל"ב טו,טו;
3. its book, chapter and verse in English, such as Nehemiah 9:5 or 2 Kgs. 15:15;
4. tanach.us's code for it, such as Neh9:5 or 1Sam1:3, or the same with spaces, as in 1 Sam 1:3;
5. a chapter and a verse alone, such as ט,יד or 9:14.  The book is then the one that the line
   names last before them or, if it names none before them, the one that it names first after
   them.

An address has the chapter twice, as its page and in its anchor.  Where the two differ, the
address names a verse of each chapter, because such a mistake in an address is a thing that a
suggestion may be about.

A chapter and a verse alone look like two sigla, such as א,ל.  A pair that a siglum list's
punctuation adjoins is not taken for a verse, but a pair of sigla that stands by itself is.

The numbers are taken as MAM's.  tanach.us's codes have the UXLC's own, which differ from
MAM's in a few chapters.
"""

import dataclasses
import re

from hkq_cmn.uxlc_external_links import TANACH_US_BOOK_CODES
from mam_intro import verse_refs
from mb_cmn import bib_locales as tbn
from mb_cmn import hebrew_verse_numerals as hvn
from mb_cmn import mam_bknas_and_std_bknas

_HEBREW_OF = {
    bk39id: mam_bknas_and_std_bknas.he_bk39_name(bk39id) for bk39id in tbn.ALL_BK39_IDS
}
_ENGLISH_OF = {
    bk39id: verse_refs.HE_BOOKS[hebrew] for bk39id, hebrew in _HEBREW_OF.items()
}
_BY_ENGLISH = {english: bk39id for bk39id, english in _ENGLISH_OF.items()}
_BY_CODE = {code: bk39id for bk39id, code in TANACH_US_BOOK_CODES.items()}
_BY_CODE |= {
    f"{code[0]} {code[1:]}": bk39id
    for code, bk39id in _BY_CODE.items()
    if code[0].isdigit()
}
_BY_HEBREW = {hebrew: bk39id for bk39id, hebrew in _HEBREW_OF.items()} | {
    short: _BY_ENGLISH[english] for short, english in verse_refs.HE_SHORT_BOOKS.items()
}


def _any_of(names):
    return "|".join(map(re.escape, sorted(names, key=len, reverse=True)))


# Each character is replaced by one, so that a place in the text is the same place in the line.
_AS_NAMES_HAVE_IT = str.maketrans({"_": " ", "״": '"', "׳": "'"})
_NUMERAL = "[א-ת]{1,3}"
# A verse's numeral may have a digit after it, the number of a word that the verse has twice.
_NOT_SIGLA_BEFORE = "(?<![א-ת0-9=,-])(?<![א-ת][\"'])"
_NOT_SIGLA_AFTER = "(?![א-ת=]|[\"'][א-ת]|,[א-ת0-9])"
_IN_HEBREW_RE = re.compile(
    rf"(?<![א-ת])[ובכלמשה]{{0,3}}(?P<book>{_any_of(_BY_HEBREW)})(?![א-ת])"
    rf"(?: (?P<page>{_NUMERAL})/טעמים"
    rf"(?:#(?P<anchor_chapter>{_NUMERAL}) (?P<anchor_verse>{_NUMERAL})(?![א-ת]))?"
    rf"| \(?(?P<chapter>{_NUMERAL}), ?(?P<verse>{_NUMERAL}){_NOT_SIGLA_AFTER})?"
    rf"|{_NOT_SIGLA_BEFORE}(?P<lone_chapter>{_NUMERAL}),(?: (?={_NUMERAL}\)))?"
    rf"(?P<lone_verse>{_NUMERAL}){_NOT_SIGLA_AFTER}"
)
_ENGLISH_BOOK_RE = re.compile(rf"(?<!\w)(?:{_any_of(_BY_ENGLISH)})(?!\w)")
_CODE_RE = re.compile(
    rf"(?<!\w)(?P<code>{_any_of(_BY_CODE)}) ?(?P<chapter>[0-9]+):(?P<verse>[0-9]+)"
)


@dataclasses.dataclass(frozen=True)
class Named:
    """A verse that a line names, and where the line starts to name it.  The book is a bk39
    id, or None if the line names no book."""

    start: int
    book: str | None
    chapter: int
    verse: int

    @property
    def bcvt(self):
        return tbn.mk_bcvtmam(self.book, self.chapter, self.verse)


def in_line(line):
    """The verses that a line names, in order.  MAM may have no such verse."""
    text = line.translate(_AS_NAMES_HAVE_IT)
    found = sorted([*_in_hebrew(text), *_in_english(text)], key=lambda each: each[0])
    books = [(start, book) for start, book, _numbers in found if book is not None]
    named = []
    for start, book, numbers in found:
        if book is None:
            before = [each for at, each in books if at < start]
            book = before[-1] if before else books[0][1] if books else None
        named += [Named(start, book, *each) for each in numbers]
    return named


def as_english(bcvt):
    """A verse's name in English, such as Nehemiah 9:5."""
    book, chapter, verse = tbn.bcvt_get_bcv_triple(bcvt)
    return f"{_ENGLISH_OF[book]} {chapter}:{verse}"


def as_hebrew(bcvt):
    """A verse's name in Hebrew, such as נחמיה ט,ה."""
    book, *numbers = tbn.bcvt_get_bcv_triple(bcvt)
    return f"{_HEBREW_OF[book]} {','.join(hvn.INT_TO_STR_DIC[x] for x in numbers)}"


def _in_hebrew(text):
    """Each place where a text names a book, a verse or both in Hebrew: where it starts, the
    book or None, and the chapter and verse of each verse."""
    for match in _IN_HEBREW_RE.finditer(text):
        pairs = {
            (match["anchor_chapter"], match["anchor_verse"]): None,
            (match["page"], match["anchor_verse"]): None,
            (match["chapter"], match["verse"]): None,
            (match["lone_chapter"], match["lone_verse"]): None,
        }
        numbers = [
            tuple(hvn.STR_TO_INT_DIC[x] for x in pair)
            for pair in pairs
            if all(x in hvn.STR_TO_INT_DIC for x in pair)
        ]
        if match["book"] is not None or numbers:
            yield match.start(), _BY_HEBREW.get(match["book"]), numbers


def _in_english(text):
    """What _in_hebrew gives, for the English and the tanach.us codes in a text."""
    for match in _ENGLISH_BOOK_RE.finditer(text):
        yield match.start(), _BY_ENGLISH[match[0]], []
    for match in _CODE_RE.finditer(text):
        numbers = int(match["chapter"]), int(match["verse"])
        yield match.start(), _BY_CODE[match["code"]], [numbers]
    for start, (book, _form, *numbers) in verse_refs.places_in_english(text):
        yield start, _BY_ENGLISH.get(book), [tuple(numbers)]
