"""The geresh marks of the Hebrew abbreviations in MAM's introduction and documentation notes.

MAM's Hebrew, and our English after it, type a geresh as an ASCII apostrophe, which is easier to
type, as they type gershayim as an ASCII double quote (gershayim.py).  By Ben's decision 89-1 of
2026-12-29, in doc/english-translation-decisions.md, that too is a shorthand, so our pages show
the true HEBREW PUNCTUATION GERESH (typed_marks.py).  The texts themselves, and our data, keep the
apostrophe.

MAM's apostrophes are single quotation marks too, and a closing one stands after a letter just as a
geresh does.  So the quotations come first:

1. An opening mark stands before a letter, at the start of a word, as in 'קרני פרה', or after one or
   two prefix letters, as in ב'כתר'.  The next apostrophe with no letter after it closes the
   quotation.  After a prefix, two letters at least must follow the opening mark, since ה'י' is a
   number, and the mark after the thousands of a year, as in ה'תרכ"ו, opens nothing either.
2. Any other apostrophe after a Hebrew letter is a geresh, at the end of a word, as in עמ', or inside
   one, as in תיג'אן.  A square bracket may stand between the letter and the mark, as in כת['].

Two apostrophes or more in a row stay, since they are the wiki's signs for italics and bold, and so
does one before a Latin letter, which makes an English possessive.  MAM types a few geresh marks as
the curly mark ’, which gets the same treatment; its quotations open with ‘.

THE WEAK POINT is a quotation in single marks with a geresh at the end of a word in it, which would
pass for the closing mark.  No quotation had one on 2026-12-29, when
doc/geresh-typed-as-apostrophe.md measured the rule.  out/geresh-words.json, which
geresh_words.py writes, lists every word that has a geresh on our pages and every quotation whose
closing mark could pass for one, so that the diff of a refresh shows each new one.
"""

import re

GERESH = "\N{HEBREW PUNCTUATION GERESH}"
LETTER = "א-ת"
_ANY_LETTER = f"{LETTER}A-Za-z"
# What can stand between a letter and the mark after it.
POINTS = (
    "\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW POINT METEG}\N{HEBREW POINT RAFE}"
    "\N{HEBREW POINT SHIN DOT}\N{HEBREW POINT SIN DOT}"
    "\N{HEBREW MARK UPPER DOT}\N{HEBREW MARK LOWER DOT}"
    "\N{HEBREW POINT QAMATS QATAN}\N{COMBINING GRAPHEME JOINER}"
)
_MARK = "(?<!')'(?!')"
# Not inside a word, nor before the last letter of an abbreviation such as כתי"ל.
_WORD_START = f"(?<![{LETTER}{POINTS}'׳])(?<![{LETTER}][\"״])"
_AFTER_PREFIX = f"(?=[{LETTER}][{POINTS}]*[{LETTER}])"
_IS_YEAR = f"(?<=ה')[{LETTER}]{{1,4}}[\"״][{LETTER}]"
_OPENING = (
    f"{_WORD_START}"
    f"(?:{_MARK}(?=[{LETTER}])|[משהוכלב]{{1,2}}{_MARK}{_AFTER_PREFIX}(?!{_IS_YEAR}))"
)
_QUOTATION = f"{_OPENING}(?:[^']|{_MARK}(?=[{LETTER}]))*{_MARK}(?![{LETTER}])"
_CURLY_QUOTATION = f"‘(?:[^‘’]|’(?=[{_ANY_LETTER}]))*’(?![{_ANY_LETTER}])"
_AFTER_LETTER = f"(?:(?<=[{LETTER}{POINTS}])|(?<=[{LETTER}{POINTS}][][]))"
_QUOTATION_OR_GERESH_RE = re.compile(
    f"(?P<quotation>{_QUOTATION}|{_CURLY_QUOTATION})"
    f"|{_AFTER_LETTER}(?:{_MARK}|’)(?![A-Za-z])"
)


def true_in(text):
    """text with a true geresh for each mark that stands for one."""
    return _QUOTATION_OR_GERESH_RE.sub(lambda m: m["quotation"] or GERESH, text)


def quotations_in(text):
    """The quotations of the text that have single marks, with their marks."""
    found = _QUOTATION_OR_GERESH_RE.finditer(text)
    return [m["quotation"] for m in found if m["quotation"]]
