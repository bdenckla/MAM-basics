"""The gershayim of the Hebrew abbreviations in MAM's introduction and documentation notes.

The introduction's Hebrew, and the English files after it, type the gershayim of an
abbreviation as an ASCII double quote, which is easier to type.  By Ben's decision of
2026-12-22, in doc/english-translation-decisions.md, that is a shorthand for HEBREW
PUNCTUATION GERSHAYIM, so both sides of a page show the true gershayim.  The texts themselves
keep the shorthand.  geresh.py does the same for the geresh.

The doc-notes' Hebrew has the shorthand too.  Rendering it replaces the quotes of a closed list of
abbreviations (py_misc/true_gershayim.py), and by Ben's decision 89-2 of 2026-12-29 this rule
replaces the rest on every page that shows the doc-notes in Hebrew.

A quote is an abbreviation's when it stands between two Hebrew letters and only one letter is
left in the word, as in כתי"ל, מ"ק-ל and וי"ו.  Any other is a quotation mark and stays, as after
the prefix of a quoted word: ה"כתר".  So does one after a prefixed vav that opens the quotation of
a single letter, as before the samekh of "פ" ו"ס".  MAM types a few gershayim as the curly mark ”,
which gets the same treatment.

What the doc-notes quote also has gershayim after a word's last letter, above all the quotations
from Meʾorot Natan, Jacob Saphir's list of questions and answers about the Aleppo Codex.  So a quote
is an abbreviation's at three more places:

1. after a number in a Masoretic note, as in ונמסר עליו ג";
2. after a short word whose long form follows in square brackets, as in בק" [בקו"ף];
3. after two letters that a pair of signs encloses, as in <הפ">.
"""

import re

from mb_cmn import hebrew_punctuation

_MARKS = "\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW POINT QAMATS QATAN}"
_ABBREVIATION_QUOTE_RE = re.compile(
    # Before the last letter of a word.
    f'(?<=[א-ת])["”](?=[א-ת](?![א-ת{_MARKS}]))'
    '(?!(?<=[^א-ת]ו")[א-ת]")'
    # After a number in a Masoretic note.
    '|(?:(?<=נמסר [א-ת])|(?<=נמסר עליו [א-ת]))["”](?![א-ת])'
    # After a short word.  Its long form, in square brackets, has the same letter.
    r'|(?<=([א-ת]))["”](?= \[[א-ת]*\1[א-ת]*["”״][א-ת]\])'
    # After two letters between a pair of signs.
    r'|(?<=[(\[<][א-ת]{2})["”](?=[)\]>])'
)


def true_in(text):
    """text with the shorthand in its abbreviations replaced by gershayim."""
    return _ABBREVIATION_QUOTE_RE.sub(hebrew_punctuation.GERSHAYIM, text)


def in_parts(parts):
    """parts, strings and mb_html's elements, with the shorthand in their abbreviations replaced.

    Each string is judged by itself, and never joined to the next.
    """
    if isinstance(parts, str):
        return true_in(parts)
    if isinstance(parts, (list, tuple)):
        return type(parts)(map(in_parts, parts))
    if not parts.get("contents"):
        return parts
    return {**parts, "contents": in_parts(parts["contents"])}
