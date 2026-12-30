"""What a doc-part's Hebrew has that its English must have too: its sigla, its pointed words and its
references to verses.

The Hebrew is Avi Kadish's prose and marks none of these but a siglum inside a quotation, so this
module finds the others by their spelling, for the checks of checks.py.  It can be wrong about a
letter that is only a letter: an entry's ``why`` then says so.
"""

import re

from mam_intro import gershayim, markup, sigla, verse_refs
from mb_cmn import hebrew_verse_numerals
from mb_misc import doc_note_english

_POINTS = "\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW POINT QAMATS QATAN}"
_IN_A_WORD = f"[א-ת{_POINTS}״׳'\"0-9\N{HEBREW PUNCTUATION MAQAF}-]"


def _alternation(names):
    """Longest first, so that ל1 is not found as ל."""
    return "|".join(re.escape(x) for x in sorted(names, key=len, reverse=True))


# It is a siglum only at Psalms 18:46, which says what it has: ג[לאחר תיקון]=.
_NUMBER_NOT_SIGLUM = "ג"
_LETTERS = [x for x in sigla.ALL if "״" not in x and "(" not in x]
_ABBREVIATIONS = [x for x in sigla.ALL if "״" in x]
_TESTIMONY = r"א(?:\([ועסקר](?:,(?:[ועסקר]|צילום))*\)|\(צילום\)|\[ס\])"
_BEFORE = "(?:מ״ק|מ״ג|מ״ס)-"
_AFTER = "-(?:כתיב|קרי|גדולות|קטנות|מ״ק|מקליד|תיקון|מערבאי|מדנחאי)"
_LETTER = f"(?:{_BEFORE})?(?:{_TESTIMONY}|(?:{_alternation(_LETTERS)}))(?:{_AFTER})?"
_ABBREVIATION = f"(?:{_alternation(_ABBREVIATIONS)})(?:{_AFTER})?"
_SIGNS = "[?!]*"
# An abbreviation may have a prefix, as in ובמג״ה, and so may a letter with a number, as in לש1.
_SIGLUM_RE = re.compile(
    f"(?<!{_IN_A_WORD})(?:"
    f"[ובהכלמש]{{0,3}}(?P<abbreviation>{_ABBREVIATION}{_SIGNS})"
    rf"|[ובלמכש]{{1,2}}(?P<numbered>(?:{_alternation(x for x in _LETTERS if x[-1].isdigit())}){_SIGNS})"
    # What joins a siglum is a word of its own, which named_sources.py has, or a prefix, as in
    # וב-ש2.
    f"|(?:[ובלמכש]{{0,2}}(?:מסורת|מסורות|שיטת|קונטרסי)-|(?:ו?ב|מ)-)?(?P<letter>{_LETTER}{_SIGNS})"
    rf")(?!{_IN_A_WORD}|(?<=[א-ת])[.:]\d)"
)
_BOOKS = _alternation(
    [
        *verse_refs.HE_BOOKS,
        "תהלים",
        "קהלת",
        "יחזקאל",
        "איוב",
        "דניאל",
        "אסתר",
        "רות",
        "איכה",
    ]
)
_SHORT_BOOKS = _alternation(map(gershayim.true_in, verse_refs.HE_SHORT_BOOKS))
# A short name may have a chapter and a verse after it with no comma between them, as in תה' פו ב.
_REFERENCE_RE = re.compile(
    "(?<![א-ת״\"'-])(?:[ובלמכש]{0,2}(?:"
    f"(?P<book>{_BOOKS})|(?P<short>{_SHORT_BOOKS})) )?"
    "(?P<chapter>[א-ת]{1,3})(?(short)(?:, ?| )|, ?)(?P<verse>[א-ת]{1,3})(?![א-ת0-9״\"'])"
)
_ENGLISH_BOOKS = {
    **verse_refs.HE_BOOKS,
    **{gershayim.true_in(k): v for k, v in verse_refs.HE_SHORT_BOOKS.items()},
}
# Words of the notes' own prose that have a point, to tell them from another word.
_POINTED_PROSE = frozenset(
    "אמֹר נִצבים נשֹא קֹהלת עֹבדיה הוסיפהּ והשמיטהּ צֵרי הצֵרי בצֵרי שווּאה שֵם".split()
)


# Words with a point in each and nothing between them but spaces and a paseq, any of whose
# letters may be in a construct that sets them apart.
_LETTER_OR_MARK = (
    f"(?:{{(?:big|small|gray|attention):[^{{}}]+}}"
    f"|[א-ת{_POINTS}\N{HEBREW PUNCTUATION MAQAF}\N{COMBINING GRAPHEME JOINER}])"
)
_CHUNK_RE = re.compile(f"{_LETTER_OR_MARK}+\N{HEBREW PUNCTUATION SOF PASUQ}?")
_BETWEEN_CHUNKS_RE = re.compile(f"[{markup.PASEQ_SPACES}{markup.PASEQ}]+")
_PASEQ_AFTER_RE = re.compile(f"[{markup.PASEQ_SPACES}]?{markup.PASEQ}")


def pointed_phrases(hebrew):
    """The pointed quotations of a doc-part's Hebrew, constructs and all, in order.  A
    paseq after a quotation's last word belongs to it."""
    spans = []
    for match in _CHUNK_RE.finditer(hebrew):
        if not markup.is_pointed(match[0]) or match[0] in _POINTED_PROSE:
            continue
        paseq = _PASEQ_AFTER_RE.match(hebrew, match.end())
        end = paseq.end() if paseq else match.end()
        if spans and _BETWEEN_CHUNKS_RE.fullmatch(hebrew, spans[-1][1], match.start()):
            spans[-1][1] = end
        else:
            spans.append([match.start(), end])
    return [hebrew[start:end] for start, end in spans]


def plain(hebrew):
    """A doc-part's Hebrew without its constructs, and with true gershayim."""
    return gershayim.true_in(doc_note_english.without_constructs(hebrew))


def pointed_words(text):
    """The pointed words in some plain text, in order."""
    return [
        word
        for word in markup.WORD_RE.findall(text)
        if markup.is_pointed(word) and word not in _POINTED_PROSE
    ]


def references(text):
    """The references to verses in some plain Hebrew, as (match, book or None, form, chapter,
    verse), where form is "whole", "abbreviated" or "no book"."""
    found = []
    last_end = None
    for match in _REFERENCE_RE.finditer(text):
        chapter, verse = (
            hebrew_verse_numerals.STR_TO_INT_DIC.get(match[part])
            for part in ("chapter", "verse")
        )
        if None in (chapter, verse) or chapter > 150 or verse > 99 and chapter != 119:
            continue
        name = match["book"] or match["short"]
        if name is None and not _may_have_no_book(match, text, last_end):
            continue
        form = "whole" if match["book"] else "abbreviated" if name else "no book"
        found.append((match, _ENGLISH_BOOKS.get(name), form, chapter, verse))
        last_end = match.end()
    return found


# What may stand between one reference and the next.
_BETWEEN_REFERENCES_RE = re.compile(
    r"(?: \([^()]*\)| \[[^\[\]]*\])?[;,–-]? ?(?:ו|ו-|וכן |וגם )?"
)
_BEFORE_A_REFERENCE_RE = re.compile("(?:לעיל|להלן|לקמן)(?: על)? $|פסוק $")
# In a list of verses or of sigla, the comma joins two of them.
_IN_A_LIST_RE = re.compile(r"פסוקים (?:[א-ת]{1,3}'?,? )*$|[=,]$|א\($")
_IN_A_LIST_AFTER_RE = re.compile(r"[=?!,\[(]|-[א-ת]*=")


def _may_have_no_book(match, text, last_end):
    """Whether a pair of letters with no book before it may be a chapter and a verse.  In a list
    of sigla, such as ל,א, each letter is a siglum."""
    if "," not in match[0]:
        return False
    before = text[: match.start()]
    if last_end is not None and _BETWEEN_REFERENCES_RE.fullmatch(
        text, last_end, match.start()
    ):
        return True
    if _BEFORE_A_REFERENCE_RE.search(before):
        return True
    if _IN_A_LIST_AFTER_RE.match(text, match.end()):
        return False
    if _IN_A_LIST_RE.search(before):
        return False
    return not {match["chapter"], match["verse"]} <= set(_LETTERS) - {
        _NUMBER_NOT_SIGLUM
    }


def sigla_with_signs(hebrew):
    """The sigla in a doc-part's Hebrew, each with its signs: first those inside quotations, which
    MAM marks, and then the others, in order."""
    quoted = doc_note_english.QUOTED_SIGLUM_RE.findall(hebrew)
    # A hyphen in the place of each keeps a prefix before it, as in ב{ל}, from passing for a siglum.
    rest = doc_note_english.QUOTED_SIGLUM_RE.sub("-", hebrew)
    return [gershayim.true_in(x) for x in quoted] + _sigla_by_spelling(plain(rest))


def _sigla_by_spelling(text):
    for match, *_ in reversed(references(text)):
        blank = "\N{REPLACEMENT CHARACTER}" * (match.end() - match.start())
        text = text[: match.start()] + blank + text[match.end() :]
    found = []
    for match in _SIGLUM_RE.finditer(text):
        siglum = match["abbreviation"] or match["numbered"] or match["letter"]
        if match["letter"] and not _is_a_siglum(siglum, match, text):
            continue
        found.append(siglum)
    return found


# After one of these words, a letter is a number or a letter.
_NOT_BEFORE_A_SIGLUM_RE = re.compile(
    "(?:פרק|פרקים|פסוק|פסוקים|בפסוק|סעיף|סימן|חלק|כרך|עמ'|הערה|שנה|גליון|אות|האות|באות|לאות|מזמור|במזמור)"
    r" (?:[א-ת]{1,3}[-–,] ?)?$"
)


def _is_a_siglum(siglum, match, text):
    bare = siglum.rstrip("?!")
    if len(bare) > 1:
        return True
    if _NOT_BEFORE_A_SIGLUM_RE.search(text[: match.start("letter")]):
        return False
    if bare == _NUMBER_NOT_SIGLUM:
        return text[match.end("letter") :][:1] in ("=", "(", "[")
    # A quoted letter, or one in parentheses, is a letter or a number, unless signs follow it.
    around = text[: match.start("letter")][-1:] + text[match.end("letter") :][:1]
    return around not in ('""', "“”", "()")
