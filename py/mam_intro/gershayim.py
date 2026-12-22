"""The gershayim of the Hebrew abbreviations in MAM's introduction.

The introduction's Hebrew, and the English files after it, type the gershayim of an
abbreviation as an ASCII double quote, which is easier to type.  By Ben's decision of
2026-12-22, in doc/english-translation-decisions.md, that is a shorthand for HEBREW
PUNCTUATION GERSHAYIM, so both sides of a page show the true gershayim, as MAM-with-doc's
documentation notes do.  The texts themselves keep the shorthand.

A quote is an abbreviation's when it stands between two Hebrew letters and only one letter is
left in the word, as in כתי"ל, מ"ק-ל and וי"ו.  Any other is a quotation mark and stays, as after
the prefix of a quoted word: ה"כתר".  So does one after a prefixed vav that opens the quotation of
a single letter, as before the samekh of "פ" ו"ס".
"""

import re

from mb_cmn import hebrew_punctuation

_MARKS = "\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW POINT QAMATS QATAN}"
_ABBREVIATION_QUOTE_RE = re.compile(
    f'(?<=[א-ת])"(?=[א-ת](?![א-ת{_MARKS}]))' '(?!(?<=[^א-ת]ו")[א-ת]")'
)


def true_in(text):
    """text with the shorthand in its abbreviations replaced by gershayim."""
    return _ABBREVIATION_QUOTE_RE.sub(hebrew_punctuation.GERSHAYIM, text)
