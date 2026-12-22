"""The sigla of the English edition of MAM's introduction, and finding them in its text.

Ben's policy of 2026-12-22, in doc/english-translation-decisions.md: a siglum that is a
letter or an abbreviation appears in the English as it does in the Hebrew, and each side has
its own hover.  The Hebrew side's is the siglum's expansion in Hebrew, and the English side's
its explanation in English.  EXPANSIONS is the one table of both, and a page's printed table
of sigla is made from it too.  A siglum that is a whole word, such as דפוסים, is translated
instead (decision 328-7), so it has no entry here.

The Hebrew expansions follow the introduction's own list of its sources
(in/mam-ws-intro/appendices.mediawiki), and the English explanations doc/sigil-decoding.md,
which is the authority for what each siglum means.

HOW A SIGLUM IS FOUND.  The Hebrew text is Avi Kadish's and marks none of its sigla, so this
module finds them by their spelling, on both sides alike:

* an abbreviation with gershayim in it, such as כתי״ל or מ״ק-ל, wherever it stands, after a
  Hebrew prefix or not (gershayim.py has already put the gershayim in);
* a letter, such as ל, or a letter with a number or a suffix, such as ש1 or ל-קרי, only in the
  notation of the variants: before an equals sign, with or without the signs ?, ! and *; in a
  list of sigla before one; or after one;
* three or more of them in a list, such as ל, ל1, ב or (ל,ש,ו), if the list is in
  parentheses or has a siglum with a number;
* one alone in parentheses after a space, as in “the manuscript (ל)”, but not א, ב or ד,
  which number the items of an enumeration, and not one that opens its element, as the
  bold (ק) of a small letter does;
* one with a letter in brackets, as א(ס) and א[ס] are, wherever it stands;
* one alone in its element, except ו, which is more often the letter.

A letter anywhere else is a letter.
"""

import re

_MANUSCRIPTS = {
    "א": ("כתר ארם צובה", "Aleppo Codex"),
    "ב": (
        "כתב־יד לונדון, הספרייה הבריטית Or. 4445 (תורה)",
        "British Library Or. 4445 (Torah)",
    ),
    "ל": ("כתב־יד לנינגרד", "Leningrad Codex"),
    "ק": ("כתב־יד קהיר לנביאים", "Cairo Codex of the Prophets"),
    "ש": ("כתב־יד ששון 507, „כתר דמשק” (תורה)", "Sassoon 507 (Torah)"),
    "ש1": ("כתב־יד ששון 1053", "Sassoon 1053"),
    "ק13": ("כתב־יד קהיר 13 (כתובים)", "Cairo 13 (Writings)"),
    "ק-מ": (
        "כתב־יד קיימברידג' Add. 1753 (כתובים)",
        "Cambridge Add. 1753 (Writings)",
    ),
    "ל-א": (
        "כתב־יד פטרבורג EVR II B 55 (נביאים וכתובים)",
        "St. Petersburg EVR II B 55 (Prophets and Writings)",
    ),
    "ל1": (
        "כתב־יד סנקט פטרבורג, פירקוביץ' B 17 (תורה)",
        "St. Petersburg, Firkovich B 17 (Torah)",
    ),
    "ק3": ("כתב־יד קהיר 18 (תורה)", "Cairo 18 (Torah)"),
    "ו": (
        "כתב־יד וושינגטון, מוזיאון המקרא, Ms. 882 (תורה)",
        "Washington, Museum of the Bible, Ms. 882 (Torah)",
    ),
    "ל3": (
        "כתב־יד סנקט פטרבורג EVR II B 10 (תורה)",
        "St. Petersburg EVR II B 10 (Torah)",
    ),
    "ל9": (
        "כתב־יד סנקט פטרבורג EVR II B 59 (תורה)",
        "St. Petersburg EVR II B 59 (Torah)",
    ),
    "ט3": ("כתב־יד טביליסי 3 (תורה)", "Tbilisi 3 (Torah)"),
    "ק25": ("כתב־יד קהיר 25 (נביאים אחרונים)", "Cairo 25 (Latter Prophets)"),
    "ב1": (
        "כתב־יד הספרייה הבריטית Or. 2210, Or. 2211 (נביאים), Or. 2375 (כתובים)",
        "British Library Or. 2210 and 2211 (Prophets) and Or. 2375 (Writings)",
    ),
    "ש2": ("כתב־יד ששון 82, „כתר שם טוב”", "Sassoon 82, Keter Shem Tov"),
    "גסטר1": (
        "כתב־יד גסטר הראשונה, הספרייה הבריטית Or. 9879 (כתובים)",
        "Gaster 1, British Library Or. 9879 (Writings)",
    ),
}
# The testimonies to the Aleppo Codex's lost parts, each named by a letter in brackets.  The
# brackets are Avi's own: round in the appendices' list of sources, and square in Chapter 3's
# lists of vowels.
_TESTIMONIES = dict.fromkeys(
    ("א(ס)", "א[ס]"),
    (
        "נוסח הכתר לפי הערותיו של יעקב ספיר ב„מאורות נתן”",
        "the Aleppo Codex according to Jacob Saphir’s notes in Meʾorot Natan",
    ),
)
_LETTER_SIGLA = {
    **_MANUSCRIPTS,
    "ד": (
        "מקראות גדולות דפוס ונציה, מהדורה שנייה, אצל ברויאר",
        "Breuer’s siglum for Miqraot Gedolot, Venice, second edition",
    ),
    **_TESTIMONIES,
    "א-כתיב": ("הכתיב בכתר ארם צובה", "the ketiv of the Aleppo Codex"),
    "א-קרי": ("הקרי בכתר ארם צובה", "the qere of the Aleppo Codex"),
    "ל-כתיב": ("הכתיב בכתב־יד לנינגרד", "the ketiv of the Leningrad Codex"),
    "ל-קרי": ("הקרי בכתב־יד לנינגרד", "the qere of the Leningrad Codex"),
}
_ABBREVIATIONS = {
    **{f"כתי״{letter}": expansion for letter, expansion in _MANUSCRIPTS.items()},
    "מ״ג": (
        "מקראות גדולות דפוס ונציה, מהדורה שנייה (רפ״ד–רפ״ו)",
        "Miqraot Gedolot, Venice, second edition (1524–1526)",
    ),
    "מ״ש": ("ספר מנחת שי", "Minḥat Shai"),
    "מ״ק-א": (
        "המסורה הקטנה בכתר ארם צובה",
        "the masorah qetannah of the Aleppo Codex",
    ),
    "מ״ק-ל": (
        "המסורה הקטנה בכתב־יד לנינגרד",
        "the masorah qetannah of the Leningrad Codex",
    ),
    "מ״ק-ק3": (
        "המסורה הקטנה בכתב־יד קהיר 18",
        "the masorah qetannah of Cairo 18",
    ),
    "מ״ס-ל": (
        "המסורה הסופית בכתב־יד לנינגרד",
        "the masorah sofit of the Leningrad Codex",
    ),
    "מג״ה": ("מקראות גדולות הכתר", "Mikra’ot Gedolot Haketer"),
    "מ״ג-ל": (
        "המסורה הגדולה בכתב־יד לנינגרד",
        "the masorah gedolah of the Leningrad Codex",
    ),
}
# Each siglum: its Hebrew expansion and its English explanation.
EXPANSIONS = {**_LETTER_SIGLA, **_ABBREVIATIONS}


def _alternation(sigla):
    """Longest first, so that ל-קרי is not found as ל."""
    return "|".join(re.escape(s) for s in sorted(sigla, key=len, reverse=True))


_LETTER = f"(?:{_alternation(_LETTER_SIGLA)})"
_SIGNS = "[?!*]*"
_ABBREVIATION_RE = re.compile(
    f'(?<![א-ת"״-])[ובהכלמש]{{0,3}}(?P<siglum>{_alternation(_ABBREVIATIONS)})'
    '(?![א-ת0-9"״-])'
)
# A letter, or a list of them, before an equals sign.  One item of the Hebrew has its opening
# bracket before the equals sign, not after it.
_LIST_RE = re.compile(
    f'(?<![א-ת0-9"״-]){_LETTER}{_SIGNS}(?:,{_LETTER}{_SIGNS})*(?=\\[?=)'
)
# Not the first letter of a pointed word, which has a mark after it.
_AFTER_RE = re.compile(
    f'(?<=\\]=){_LETTER}(?![א-ת0-9"״\\[=-]|[\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW POINT QAMATS QATAN}])'
)
_PARENTHESIZED_RE = re.compile(f"(?<= \\()(?![אבד]\\)){_LETTER}(?=\\)(?![א-ת]))")
_LONG_LIST_RE = re.compile(
    f'(?<![א-ת0-9"״-]){_LETTER}(?:, ?{_LETTER}){{2,}}(?![א-ת0-9"״=-])'
)
_TESTIMONY_RE = re.compile(f'(?<![א-ת0-9"״-])(?:{_alternation(_TESTIMONIES)})')
_LETTER_RE = re.compile(_LETTER)


def split(text):
    """text as (is a siglum, substring) pairs, in order, with nothing dropped."""
    spans = [m.span("siglum") for m in _ABBREVIATION_RE.finditer(text)]
    for match in _LIST_RE.finditer(text):
        for letter in _LETTER_RE.finditer(match.group()):
            spans.append((match.start() + letter.start(), match.start() + letter.end()))
    for match in _LONG_LIST_RE.finditer(text):
        around = text[match.start() - 1 : match.start()] + text[match.end() :][:1]
        if around == "()" or re.search("[0-9]", match.group()):
            for letter in _LETTER_RE.finditer(match.group()):
                start = match.start()
                spans.append((start + letter.start(), start + letter.end()))
    for pattern in (_AFTER_RE, _PARENTHESIZED_RE, _TESTIMONY_RE):
        spans.extend(m.span() for m in pattern.finditer(text))
    if text in _LETTER_SIGLA and "-" not in text and text != "ו" and not spans:
        # A letter alone in its element, as the bold ד of a quotation from Breuer is.
        spans.append((0, len(text)))
    parts = []
    end = 0
    for start, stop in sorted(set(spans)):
        if start < end:
            raise ValueError(f"overlapping sigla in {text!r}")
        parts.append((False, text[end:start]))
        parts.append((True, text[start:stop]))
        end = stop
    parts.append((False, text[end:]))
    return [(is_siglum, part) for is_siglum, part in parts if part]
