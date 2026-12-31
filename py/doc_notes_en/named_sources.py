"""The sources that MAM's doc-notes name in whole words, and their English.

By Ben's decision 328-7 (doc/english-translation-decisions.md), a siglum that is a letter or an
abbreviation stays in Hebrew, but a source whose name is a whole word is translated.  This is the
one table of those names.  It has the exception too, the name of the Yemenite codices, which stays
in Hebrew.  checks.py asks that each name in a doc-part's Hebrew have its English in the doc-part's
English, as many times.  A name with a siglum joined to it, such as שיטת-א, is here too, since its
word is translated and its siglum stays.

Each name is a pattern of the word without its prefixes, in the Hebrew after gershayim.true_in, and
its English is a pattern of the words that may render it.
"""

import re
from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class NamedSource:
    """A source's name: what the Hebrew has, and what the English must."""

    hebrew: str
    english: str
    # What the word does not follow.
    not_after: str = ""


# The manuscripts that the notes name by the city of St. Petersburg and a shelf mark, with the notes'
# own spellings of the city.  The English has the shelf mark alone, by Ben's decision 108-1
# (doc/english-translation-decisions.md).
_SHELF_MARK = r"(?:פטרבורג|פרטבורג|פטרגבורג)-?EVR-(?P<collection>[IVX]+)-(?P<shelf>[A-Z][a-z]*\.?)-(?P<number>\d+)"
SHELF_MARK_RE = re.compile(_SHELF_MARK)
_NAMED_SOURCES = (
    NamedSource("דפוסים", r"\b[Pp]rinted tradition\b"),
    NamedSource("קורן", r"\bKoren\b"),
    NamedSource("ברויאר", r"\bBreuer\b"),
    NamedSource("סימנים", r"\bSimanim\b"),
    NamedSource("מכון ממרא", r"\bMechon Mamre\b"),
    NamedSource("דותן", r"\bDotan\b"),
    NamedSource("ייבין", r"\bYeivin\b"),
    NamedSource("ויינברג", r"\bWeinberg\b"),
    NamedSource("גינצבורג", r"\bGinsburg\b"),
    NamedSource("היידנהיים", r"\bHeidenheim\b"),
    NamedSource("לטריס", r"\bLetteris\b"),
    NamedSource("עופר", r"\bOfer\b"),
    NamedSource("פינפר", r"\bFinfer\b"),
    # Two words for one source, by Ben's decision of 2026-12-26.  Not the qualifier of ל-מקליד,
    # which is a siglum.
    NamedSource("מקליד|הקלדה", r"\b(?:WLC|UXLC)\b", not_after="ל-"),
    # Not the Haketer of מקראות גדולות הכתר, nor another crown, such as כתר שם טוב.
    NamedSource(
        "כתר(?! (?:שם טוב|ירושלים|דמשק|תורה|לישועה))",
        r"\bAleppo Codex\b",
        not_after="גדולות ",
    ),
    NamedSource("מקראות גדולות הכתר", r"\bMikra’ot Gedolot Haketer\b"),
    NamedSource("כתר ירושלים", r"\bJerusalem Crown\b"),
    NamedSource("כתר שם טוב", r"\bKeter Shem Tov\b"),
    # Ben, 2026-12-30: the English leaves these in Hebrew.  In a book's title it transliterates.
    NamedSource("תיג'?אן", r"\$tijan\b|\bMaḥberet ha-Tijan\b"),
    NamedSource("תאג'", r"\$taj\b"),
    NamedSource("ליסבון", r"\bLisbon\b"),
    NamedSource("ונציה", r"\bVen(?:ice|etian)\b"),
    NamedSource("פריז", r"\bParis\b"),
    NamedSource("ותיקן", r"\bVatican\b"),
    NamedSource("קהיר", r"\bCairo\b"),
    NamedSource("מסורת-|מסורות-", r"\bMasorah of\b"),
    NamedSource("שיטת-", r"\bmethod of\b"),
    NamedSource("קונטרסי-", r"\bMasorah quires of\b"),
)


def _hebrew_re(name):
    before = f"(?<!{name.not_after})" if name.not_after else ""
    # A name that ends in a hyphen has a siglum joined to it.
    after = "" if name.hebrew.endswith("-") else "(?![א-ת״])"
    return re.compile(f"(?<![א-ת״]){before}[ובהכלמש]{{0,4}}(?:{name.hebrew}){after}")


_NAMES = [(_hebrew_re(x), re.compile(x.english), x.hebrew) for x in _NAMED_SOURCES]


def shelf_mark_in_english(match):
    """The English name of a St. Petersburg manuscript that SHELF_MARK_RE found: its shelf mark."""
    marks = (match["collection"], match["shelf"], match["number"])
    return f"EVR {' '.join(marks)}"


def missing(hebrew, english):
    """The names in a doc-part's Hebrew that its English has fewer times, each with the two
    counts.  hebrew has had gershayim.true_in, and english is the text with its constructs.
    """
    found = []
    for hebrew_re, english_re, name in _NAMES:
        counts = len(hebrew_re.findall(hebrew)), len(english_re.findall(english))
        if counts[0] > counts[1]:
            found.append((name, *counts))
    shelf_marks = Counter(
        shelf_mark_in_english(m) for m in SHELF_MARK_RE.finditer(hebrew)
    )
    for name, count in shelf_marks.items():
        if count > (
            in_english := len(re.findall(re.escape(name) + r"(?!\d)", english))
        ):
            found.append((name, count, in_english))
    return found
