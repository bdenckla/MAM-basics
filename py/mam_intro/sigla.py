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
  Hebrew prefix or not (gershayim.py has already put the gershayim in), but not מ״ג before
  the name of a press other than Venice's, where it means any edition of its kind;
* a letter, such as ל, or a letter with a number or a suffix, such as ש1 or ל-קרי, only in the
  notation of the variants, alone or in a list of sigla, with or without the signs ?, ! and *.
  The Hebrew's notation has an equals sign, and the siglum stands before it or after it.  The
  English has words in its place, by Ben's decision 83-1 of 2026-12-28, and the siglum stands
  before “has” or “have”, or after “as in”, “that is”, “(in” or a pointed word and “in”.  A
  letter after “the” is only a letter, as in “the first ו has a shewa”;
* three or more of them in a list, such as ל, ל1, ב or (ל,ש,ו), if the list is in
  parentheses or has a siglum with a number;
* one alone in parentheses after a space, as in “the manuscript (ל)”, but not א, ב or ד,
  which number the items of an enumeration, and not one that opens its element, as the
  bold (ק) of a small letter does;
* one after the words “Ms.” or כת״י, as in “Ms. ל3”;
* one with a letter in brackets, as א(ס) and א[ס] are, and א-צילום, wherever they stand;
* one that is the whole text of its element, as the bold ל of “according to ל” is, with or
  without quotation marks round it in the element, except ו, which is more often the letter.
  The caller says whether it is (inline.py), since a prefix before a link, and a
  bold letter of a word or of a verse's number, look the same.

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
    "ל-מ": ("כתב־יד ליהמן (תורה)", "Lehmann manuscript (Torah)"),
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
    "ק2": ("כתב־יד קהיר 27 (נביאים ראשונים)", "Cairo 27 (Former Prophets)"),
    "ק25": ("כתב־יד קהיר 25 (נביאים אחרונים)", "Cairo 25 (Latter Prophets)"),
    "ל12": (
        "כתב־יד סנקט פטרבורג, פירקוביץ' II 94",
        "St. Petersburg, Firkovich II 94",
    ),
    "ל13": (
        "כתב־יד סנקט פטרבורג, פירקוביץ' II 34",
        "St. Petersburg, Firkovich II 34",
    ),
    # Yeivin's siglum for a manuscript of Psalms of which the Genizah had parts (The Aleppo Codex,
    # chapter 56, section 30, pp. 374-375).  Not Cambridge Add. 1753, which MAM calls ק-מ.
    "ת": (
        "דפים מגניזת קהיר בקיימברידג', באוקספורד ובניו יורק (קטעים מתהלים)",
        "leaves from the Cairo Genizah at Cambridge, Oxford and New York (parts of Psalms)",
    ),
    "ב1": (
        "כתב־יד לונדון, הספרייה הבריטית Or. 2210, Or. 2211 ו־Or. 2375 (נביאים וכתובים)",
        "British Library Or. 2210, Or. 2211 and Or. 2375 (Prophets and Writings)",
    ),
    "ש2": ("„כתר שם טוב”, כתב־יד ששון 82", "Keter Shem Tov, Sassoon 82"),
    "ת451": (
        "כתב־יד תימני, לשעבר מאיר בניהו ת 451 (כתובים)",
        "a Yemenite manuscript, formerly Meir Benayahu T 451 (Writings)",
    ),
}
_GASTER = (
    "כתב־יד גסטר הראשונה, הספרייה הבריטית Or. 9879 (קטעים מהכתובים)",
    "the first Gaster manuscript, British Library Or. 9879 (parts of the Writings)",
)
# The testimonies to the Aleppo Codex's lost parts, each named by a letter in brackets.  The
# brackets are Avi's own: round in the appendices' list of sources, and square in Chapter 3's
# lists of vowels.
_TESTIMONIES = {
    **dict.fromkeys(
        ("א(ס)", "א[ס]"),
        (
            "נוסח הכתר לפי הערותיו של יעקב ספיר ב„מאורות נתן”",
            "the Aleppo Codex according to Jacob Saphir’s notes in Meʾorot Natan",
        ),
    ),
    "א(ו)": (
        "נוסח הכתר לפי הערותיו של הרב שמואל ויטל בשו״ת „באר מים חיים”",
        "the Aleppo Codex according to Rabbi Shemuel Vital’s notes in Beʾer Mayim Ḥayyim",
    ),
    "א(ע)": (
        "נוסח הכתר לפי הערותיו של ישי עמאדי",
        "the Aleppo Codex according to Yishai Amadi’s notes",
    ),
    "א(ק)": (
        "נוסח הכתר לפי הערותיו של יהושע קמחי",
        "the Aleppo Codex according to Yehoshua Kimchi’s notes",
    ),
    "א(ר)": (
        "נוסח הכתר לפי רשימותיו של משה דוד קאסוטו",
        "the Aleppo Codex according to M. D. Cassuto’s notes",
    ),
}
_LETTER_SIGLA = {
    **_MANUSCRIPTS,
    "ד": (
        "מקראות גדולות דפוס ונציה, מהדורה שנייה, אצל ברויאר",
        "Breuer’s siglum for Mikra’ot Gedolot, Venice, second edition",
    ),
    **_TESTIMONIES,
    "א-צילום": (
        "הצילומים של כמה עמודים מהתורה בכתר ארם צובה",
        "the photographs of a few pages of the Torah in the Aleppo Codex",
    ),
    "גסטר1": _GASTER,
    "א-כתיב": ("הכתיב בכתר ארם צובה", "the ketiv of the Aleppo Codex"),
    "א-קרי": ("הקרי בכתר ארם צובה", "the qere of the Aleppo Codex"),
    "ל-כתיב": ("הכתיב בכתב־יד לנינגרד", "the ketiv of the Leningrad Codex"),
    "ל-קרי": ("הקרי בכתב־יד לנינגרד", "the qere of the Leningrad Codex"),
}
_ABBREVIATIONS = {
    **{f"כתי״{letter}": expansion for letter, expansion in _MANUSCRIPTS.items()},
    "כתי״ג": _GASTER,
    "כתי״ה": ("קודקס היללי", "Codex Hilleli"),
    "מ״ג": (
        "מקראות גדולות דפוס ונציה, מהדורה שנייה (רפ״ד–רפ״ו)",
        "Mikra’ot Gedolot, Venice, second edition (1524–1526)",
    ),
    "מ״ש": ("ספר מנחת שי", "Minḥat Shai"),
    "רמ״ה": (
        "ר' מאיר הלוי אבולעפיה, בעל „מסורת סייג לתורה”",
        "Rabbi Meir ha-Levi Abulafia, author of Masoret Seyag la-Torah",
    ),
    "בה״ל": (
        "מהדורת במברגר, הילדסהיימר ולהמן",
        "the edition of Bamberger, Hildesheimer and Lehmann",
    ),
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

# THE SIGLA OF MAM'S DOC-NOTES.  The doc-notes have a few sigla that the introduction's text does
# not, and join a qualifier to many: ש1-כתיב is the ketiv of ש1.  These stay out of EXPANSIONS,
# since each of its letters is looked for in the introduction's text, where a ה is only a letter.
_DOC_NOTE_SIGLA = {
    "ה": _ABBREVIATIONS["כתי״ה"],
    # Only at Psalms 18:46.  Elsewhere a ג by itself is a number.
    "ג": _GASTER,
    "ל34": (
        "כתב־יד סנקט פטרבורג EVR II B 34 (כתובים)",
        "St. Petersburg EVR II B 34 (Writings)",
    ),
    "א(צילום)": _LETTER_SIGLA["א-צילום"],
    "מ״ג-ונציה": _ABBREVIATIONS["מ״ג"],
    # Avi Kadish explained the next two in MAM-basics#416, on 2026-12-24.  The first is only at
    # 2 Kings 8:6, and the second only at 2 Samuel 8:3.
    "ק27": _MANUSCRIPTS["ק2"],
    "או״א(97)": ("רשימה 97 ב„אכלה ואכלה”", "list 97 of Okhlah we-Okhlah"),
}
# Every siglum that needs no qualifier.
ALL = frozenset([*EXPANSIONS, *_DOC_NOTE_SIGLA])
# What a qualifier names of its source, as doc/sigil-decoding.md's table of qualifiers has it, each
# phrase with {} where the source's name stands.
_QUALIFIERS_AFTER = {
    "כתיב": ("הכתיב ב{}", "the ketiv of {}"),
    "קרי": ("הקרי ב{}", "the qere of {}"),
    "גדולות": ("רשימת האותיות הגדולות ב{}", "the list of large letters of {}"),
    "קטנות": ("רשימת האותיות הקטנות ב{}", "the list of small letters of {}"),
    "מ״ק": ("המסורה הקטנה ב{}", "the masorah qetannah of {}"),
    # Avi Kadish explained the next four in MAM-basics#416, on 2026-12-24.  The English of the
    # first is by Ben's decision of 2026-12-26 in doc/english-translation-decisions.md.
    "מקליד": ("נוסח המקליד של {}", "{} as WLC or UXLC has it"),
    "תיקון": ("הנוסח אחרי תיקון ב{}", "the text after a correction in {}"),
    "מערבאי": (
        "נוסח מערבאי לפי המסורה ב{}",
        "the text of the Westerners according to the Masorah of {}",
    ),
    "מדנחאי": (
        "נוסח מדנחאי לפי המסורה ב{}",
        "the text of the Easterners according to the Masorah of {}",
    ),
}
_QUALIFIERS_BEFORE = {
    "מ״ק": ("המסורה הקטנה ב{}", "the masorah qetannah of {}"),
    "מ״ג": ("המסורה הגדולה ב{}", "the masorah gedolah of {}"),
    "מ״ס": ("המסורה הסופית ב{}", "the masorah sofit of {}"),
}
_NAMES_WITH_AN_ARTICLE = frozenset(
    [
        "Aleppo Codex",
        "Leningrad Codex",
        "Cairo Codex of the Prophets",
        "Lehmann manuscript",
    ]
)
_TESTIMONIES_TOGETHER_RE = re.compile(r"א\((?P<letters>[^(),]+(?:,[^(),]+)+)\)")


def hovers(siglum):
    """A doc-note's siglum's Hebrew expansion and English explanation.  A siglum with a
    qualifier has them made from its parts, since the qualifiers are not sigla of their own
    (doc/sigil-decoding.md, “Qualifiers Attached To Sigla”)."""
    if found := EXPANSIONS.get(siglum) or _DOC_NOTE_SIGLA.get(siglum):
        return found
    if match := _TESTIMONIES_TOGETHER_RE.fullmatch(siglum):
        each = [hovers(f"א({letter})") for letter in match["letters"].split(",")]
        return tuple("; ".join(side) for side in zip(*each))
    before, _hyphen, after = siglum.rpartition("-")
    if before and after in _QUALIFIERS_AFTER:
        return _qualified(_QUALIFIERS_AFTER[after], before)
    before, _hyphen, after = siglum.partition("-")
    if after and before in _QUALIFIERS_BEFORE:
        return _qualified(_QUALIFIERS_BEFORE[before], after)
    raise ValueError(f"no siglum {siglum!r} in mam_intro/sigla.py")


def _qualified(qualifier, siglum):
    # Breuer's ד is explained as a siglum of his, so what it stands for is taken from מ״ג.
    hebrew, english = hovers("מ״ג" if siglum == "ד" else siglum)
    # The books that a manuscript has say nothing about its ketiv or its masorah.
    hebrew, english = (re.sub(r" \([^()]*\)$", "", x) for x in (hebrew, english))
    article = "the " if english in _NAMES_WITH_AN_ARTICLE else ""
    return qualifier[0].format(hebrew), qualifier[1].format(f"{article}{english}")


def with_superscript(base, superscript):
    """The siglum of this table that another writer's siglum with a superscript means."""
    joiner = "" if superscript.isdigit() else "-"
    return f"{base}{joiner}{superscript}"


def _alternation(sigla):
    """Longest first, so that ל-קרי is not found as ל."""
    return "|".join(re.escape(s) for s in sorted(sigla, key=len, reverse=True))


_LETTER = f"(?:{_alternation(_LETTER_SIGLA)})"
_SIGNS = "[?!*]*"
_ABBREVIATION_RE = re.compile(
    f'(?<![א-ת"״-])[ובהכלמש]{{0,3}}(?P<siglum>{_alternation(_ABBREVIATIONS)})'
    '(?![א-ת0-9"״-])(?!(?<=מ״ג) דפוס (?!ונציה))'
)
_MARKS = "\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW POINT QAMATS QATAN}"
_LETTERS_WITH_SIGNS = f"{_LETTER}{_SIGNS}(?:,{_LETTER}{_SIGNS})*"
# A letter, or a list of them, before an equals sign, and not the end of a pointed word.  One
# item of the Hebrew has its opening bracket before the equals sign, not after it.
_LIST_RE = re.compile(f'(?<![א-ת0-9"״{_MARKS}-]){_LETTERS_WITH_SIGNS}(?=\\[?=)')
# After one, which stands after a bracket.  Not the first letter of a pointed word, which has a
# mark after it.
_AFTER_RE = re.compile(
    f'(?:(?<=\\]=)|(?<=\\]\\*=)|(?<=\\) =)|(?<=[(\\[]=)){_LETTERS_WITH_SIGNS}(?![א-ת0-9"״={_MARKS}-])'
)
# The same in the words of the English, where a list may have a space after a comma and end with
# the printed tradition.
_ENGLISH_LIST = f"{_LETTER}{_SIGNS}(?:, ?{_LETTER}{_SIGNS})*"
_BEFORE_HAS_RE = re.compile(
    f'(?<![א-ת0-9"״{_MARKS}-])(?<!the )(?<!the first ){_ENGLISH_LIST}'
    "(?=(?: and the printed tradition)? (?:has|have)\\b)"
)
_AFTER_WORDS_RE = re.compile(
    f"(?:(?<=as in )|(?<=that is, )|(?<=\\(in )|(?<=[א-ת{_MARKS}] in ))"
    f'{_ENGLISH_LIST}(?![א-ת0-9"״{_MARKS}-])'
)
_PARENTHESIZED_RE = re.compile(f"(?<= \\()(?![אבד]\\)){_LETTER}(?=\\)(?![א-ת]))")
_LONG_LIST_RE = re.compile(
    f'(?<![א-ת0-9"״-]){_LETTER}(?:, ?{_LETTER}){{2,}}(?![א-ת0-9"״=-])'
)
_TESTIMONY_RE = re.compile(
    f'(?<![א-ת0-9"״-])(?:{_alternation([*_TESTIMONIES, "א-צילום"])})'
)
_AFTER_MS_RE = re.compile(f'(?:(?<=כת״י )|(?<=Ms\\. )){_LETTER}(?![א-ת0-9"״-])')
_LETTER_RE = re.compile(_LETTER)
_QUOTED_RE = re.compile(f'["“](?P<siglum>{_LETTER})["”]')


def split(text, is_whole_element=False):
    """text as (is a siglum, substring) pairs, in order, with nothing dropped."""
    spans = [m.span("siglum") for m in _ABBREVIATION_RE.finditer(text)]
    for pattern in (_LIST_RE, _AFTER_RE, _BEFORE_HAS_RE, _AFTER_WORDS_RE):
        for match in pattern.finditer(text):
            start = match.start()
            for letter in _LETTER_RE.finditer(match.group()):
                spans.append((start + letter.start(), start + letter.end()))
    for match in _LONG_LIST_RE.finditer(text):
        around = text[match.start() - 1 : match.start()] + text[match.end() :][:1]
        if around == "()" or re.search("[0-9]", match.group()):
            for letter in _LETTER_RE.finditer(match.group()):
                start = match.start()
                spans.append((start + letter.start(), start + letter.end()))
    for pattern in (_PARENTHESIZED_RE, _TESTIMONY_RE, _AFTER_MS_RE):
        spans.extend(m.span() for m in pattern.finditer(text))
    quoted = _QUOTED_RE.fullmatch(text)
    letter = quoted["siglum"] if quoted else text
    is_letter = letter in _LETTER_SIGLA and "-" not in letter and letter != "ו"
    if is_whole_element and is_letter and not spans:
        # As the bold ד of a quotation from Breuer is, or the bold “א” of a list of names.
        spans.append(quoted.span("siglum") if quoted else (0, len(text)))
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
