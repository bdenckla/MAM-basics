"""The English of one of MAM's documentation notes, as HTML elements.

Several of the site's pages show a single note, or a part of one, in English, and the edition
MAM-with-engdoc shows them all.  Ben's policy of 2026-12-22 for that English is in
doc/english-translation-decisions.md: technical terms are in unpointed Hebrew with a
transliteration on hover, and sigla stand as in the Hebrew with an English explanation on hover.
The name of the Yemenite codices, $tijan, is a term too, whose hover says what they are.
The terms and the sigla come from the tables of the English edition of MAM's introduction,
mam_intro/terms.py and mam_intro/sigla.py, so that the notes and the introduction cannot disagree.

THE TEXT.  An English text has these constructs, and raises on Hebrew outside them:

* ``$merkha`` is a term of terms.HEBREW, and terms.hover gives its hover;
* ``{ל}``, ``{ש1?}`` and ``{כתי"ל}`` are sigla that sigla.hovers explains.  The signs ? and !, which
  may follow a siglum, have hovers of their own.  ``{!}`` is a sign that follows something else,
  such as a source whose name is translated;
* ``{any:מ״ג}`` is a siglum of _ANY_PRINTING, which shows as מ״ג with the title of its book alone on
  hover.  It is for a note that means another printing of the book than the siglum does by itself;
* ``{h:ת}`` and ``{h:בנהר פרת}`` are other unpointed Hebrew, one letter or more;
* a pointed word, or several with spaces or a paseq between them, stands bare.  ``{q:...}`` is
  for a quotation that has something else in it, such as brackets;
* ``{{rtl|{א}({h:ע,ק})}}`` is one item that has sigla and other Hebrew in it, with only punctuation
  between them.  It reads from right to left as one piece;
* ``{big:X}``, ``{small:X}``, ``{gray:X}`` and ``{attention:X}`` set letters of a Hebrew word apart,
  within a bare word or within ``{h:...}`` or ``{q:...}``.  The last is for a letter that the note
  draws attention to;
* ``''...''`` is in italics, as the title of a book is, and ``'''...'''`` in bold;
* ``[label](https://...)`` is a link.  The label may have terms and sigla in it, and the address has
  no parentheses;
* ``{{added|text}}`` is something that only the English has, such as the translation of a quoted
  Masoretic note.  It shows in square brackets and in gray.  A square bracket that the text itself
  has is one that the Hebrew has too;
* ``{{corrected|text|Hebrew|note}}`` is the correction of a mistake in the Hebrew.  The text is the
  right English, the Hebrew is the words that it corrects, and the note, which shows on hover, says
  what the Hebrew has;
* an abbreviation may have an ASCII double quote for its gershayim, and an ASCII apostrophe for a
  geresh, and a quotation has the signs < and > where the Hebrew does, as in the introduction's
  files.

A term's transliteration in the text raises too, so that no term is left unconverted.
"the printed tradition" gets the hover of printed_tradition.py.  "WLC" and "UXLC", the English of
המקליד and הקלדה, and "EVR", which begins a shelf mark of St. Petersburg, get those of NAMES.

THE NOTATION OF THE NOTES.  In the Hebrew an equals sign says what a source has, and in the English
words say it, by Ben's decision 83-2 of 2026-12-28: "{ל} has ...".  A note that opens with an equals
sign has MAM itself before it, so its English opens with "MAM has ", as in "MAM has the same as {ל}".
"""

import re

from mam_intro import gershayim, markup, sigla, terms, typed_marks
from mam_intro.explanations import added, corrected, explained
from mb_author import author
from mb_misc import mb_html, printed_tradition

_TERM_RE = r"\$[a-z]\w*"
_CORRECTED_RE = re.compile(
    r"\{\{corrected\|(?P<text>(?:[^{}|]|\{[^{}|]*\})+)\|(?P<hebrew>[^{}|]+)\|(?P<note>[^{}|]+)\}\}"
)
_RTL_RE = re.compile(r"\{\{rtl\|(?P<text>(?:[^{}]|\{[^{}]*\})+)\}\}")
_ADDED_RE = re.compile(r"\{\{added\|(?P<text>(?:[^{}]|\{[^{}]*\})+)\}\}")
_LINK_RE = re.compile(r"\[(?P<label>[^\[\]]+)\]\((?P<href>https?://[^\s()]+)\)")
_BOLD_RE = re.compile(r"'''(?P<text>.+?)'''")
_ITALICS_RE = re.compile(r"''(?P<text>.+?)''")
_TOKEN_RE = re.compile(
    "("
    + "|".join(
        [
            # As _CORRECTED_RE, _RTL_RE, _ADDED_RE and _LINK_RE, without their groups, which split
            # would return too.
            r"\{\{corrected\|(?:[^{}|]|\{[^{}|]*\})+\|[^{}|]+\|[^{}|]+\}\}",
            r"\{\{rtl\|(?:[^{}]|\{[^{}]*\})+\}\}",
            r"\{\{added\|(?:[^{}]|\{[^{}]*\})+\}\}",
            r"\[[^\[\]]+\]\(https?://[^\s()]+\)",
            r"\{[^{}]*\}",
            _TERM_RE,
            "'''.+?'''",
            "''.+?''",
        ]
    )
    + ")"
)
_SIGLUM_RE = re.compile(r"(?P<siglum>[^?!]*)(?P<signs>[?!]*)")
# The construct of a siglum in a doc-part's Hebrew, which has it only for one inside a quotation,
# the only kind that MAM marks: template_names.QUOTED_SIGIL.
QUOTED_SIGLUM_RE = re.compile(r"\{([^{}:]+)\}")
_HEBREW_RE = re.compile("[\u0590-\u05ff\ufb1d-\ufb4f]")
# The signs, each with its hover.
SIGNS = {
    "?": "a sign of doubt: this is not certain",
    "!": "a sign of surprise: this is unexpected",
}
# The names in plain letters that have a hover: those of the digital transcription of the Leningrad
# Codex, and EVR, which begins a shelf mark of St. Petersburg.  Ben's decisions on them, of
# 2026-12-26 and 2026-12-30, are in doc/english-translation-decisions.md.
NAMES = {
    "WLC": (
        "In MAM’s notes, המקליד (“the transcriber”) and הקלדה (“the transcription”), which we"
        " translate as “WLC”, mean the Westminster Leningrad Codex, the digital transcription of"
        " the Leningrad Codex from which MAM began."
    ),
    "UXLC": (
        "In MAM’s notes, המקליד (“the transcriber”) and הקלדה (“the transcription”), which we"
        " translate here as “UXLC”, mean the Unicode/XML Leningrad Codex, the edition at tanach.us"
        " that began from WLC 4.20 and has been corrected since."
    ),
    "EVR": (
        "EVR begins a shelf mark of the National Library of Russia, in St. Petersburg. MAM’s notes"
        " usually name the city too: פטרבורג."
    ),
}
_NAME_RE = re.compile(rf"\b({'|'.join(NAMES)})\b")
# Each siglum that {any:...} may have, with the title of its book in Hebrew and in English.
_ANY = "any:"
_ANY_PRINTING = {"מ״ג": ("מקראות גדולות", "Mikra’ot Gedolot")}
# The titles that have a term's word in them.
_TITLES_RE = re.compile("Mishneh Torah|Maḥberet ha-Tijan")
# Letters that a word sets apart.  Inside this module a private-use character opens them, one for
# each way, and another closes them, so that they do not divide the word.
_WAYS = {
    "big": "\U0000e020",
    "small": "\U0000e021",
    "gray": "\U0000e022",
    "attention": "\U0000e024",
}
_CLOSER = "\U0000e023"
# The classes that MAM-with-doc's stylesheet has for them.
_CLASSES = {
    _WAYS["big"]: "mam-letter-large",
    _WAYS["small"]: "mam-letter-small",
    _WAYS["gray"]: "mam-font-color-gray",
    _WAYS["attention"]: "mam-letter-attention",
}
_OPENERS = "".join(_WAYS.values())
_SET_APART_RE = re.compile(rf"\{{({'|'.join(_WAYS)}):([^{{}}]+)\}}")
_APART_RE = re.compile(f"([{_OPENERS}])([^{_CLOSER}]+){_CLOSER}")


def translation(text, hebrew):
    """The elements of the text, which translates hebrew, once its quotations are checked."""
    check_quotations(text, hebrew)
    return elements(text)


def elements(text):
    """The text as an element's contents: a list of strings and of mb_html's elements."""
    return typed_marks.in_parts(_elements(text))


def _elements(text):
    """The same with each geresh and each sign around a quotation as it is typed, for a text or for
    a part of one."""
    pieces = _TOKEN_RE.split(_with_letters_marked(text))
    return [x for piece in pieces if piece for x in _rendered(piece)]


def html(text):
    """The text as a string of HTML."""
    return mb_html.el_to_str_for_sef(mb_html.span(elements(text)))[6:-7]


def check_quotations(text, hebrew):
    """Raise unless each siglum, with its signs, and each other piece of Hebrew in the text,
    terms apart, is in hebrew too, the Hebrew that the text translates."""
    text, hebrew = without_corrections(text, hebrew)
    hebrew = gershayim.true_in(without_constructs(hebrew))
    for _is_siglum, quoted in quotations(text):
        if quoted not in hebrew:
            raise ValueError(f"{quoted!r} is not in the Hebrew {hebrew!r}")


def without_corrections(text, hebrew):
    """The text without its corrections, and the Hebrew without the words that they correct."""
    for match in _CORRECTED_RE.finditer(text):
        if hebrew.count(match["hebrew"]) != 1:
            raise ValueError(f"{match['hebrew']!r} is not once in {hebrew!r}")
        hebrew = hebrew.replace(match["hebrew"], "")
    return _CORRECTED_RE.sub("", text), hebrew


def with_corrections_as_shown(text):
    """The text with each correction as it shows, without the words it corrects and its note."""
    return _CORRECTED_RE.sub(r"\g<text>", text)


def without_additions(text):
    """The text without what only the English has."""
    return _ADDED_RE.sub("", text)


def without_constructs(hebrew):
    """The Hebrew of a doc-part as plain text, without its links, its bold, the letters it sets
    apart and the braces of a siglum in a quotation.  A doc-part's Hebrew has no other construct.
    """
    hebrew = _SET_APART_RE.sub(r"\2", hebrew)
    hebrew = QUOTED_SIGLUM_RE.sub(r"\1", hebrew)
    return _BOLD_RE.sub(r"\g<text>", _LINK_RE.sub(r"\g<label>", hebrew))


def links(text):
    """The addresses of the links in the text, or in a doc-part's Hebrew."""
    return [match["href"] for match in _LINK_RE.finditer(text)]


def quotations(text):
    """What the text has from the Hebrew, terms apart, in order: a list of pairs, whether it is a
    siglum, and then the siglum with its signs or the quoted Hebrew, as plain text.  The siglum of
    ``{any:מ״ג}`` is מ״ג.  A siglum in an addition is the English's own, so it is left out.
    """
    pieces = _TOKEN_RE.split(_with_letters_marked(text))
    return [found for piece in pieces for found in _quoted(piece)]


def _quoted(piece):
    if match := _LINK_RE.fullmatch(piece):
        return quotations(match["label"])
    if match := _BOLD_RE.fullmatch(piece):
        return quotations(match["text"])
    if _ITALICS_RE.fullmatch(piece):
        return []
    if match := _RTL_RE.fullmatch(piece):
        return quotations(match["text"])
    if match := _ADDED_RE.fullmatch(piece):
        return [x for x in quotations(match["text"]) if not x[0]]
    if piece.startswith("{{"):
        raise ValueError(f"a correction among the quotations: {piece!r}")
    if not piece.startswith("{"):
        plain = _APART_RE.sub(r"\2", piece)
        return [(False, m[0]) for m in markup.PHRASE_RE.finditer(plain)]
    inner = piece[1:-1]
    if _is_siglum(inner):
        return [(True, gershayim.true_in(inner.removeprefix(_ANY)))]
    _kind, _colon, quoted = inner.partition(":")
    return [(False, gershayim.true_in(_APART_RE.sub(r"\2", quoted)))]


def _is_siglum(inner):
    """Whether what stands between two braces is a siglum, with or without ``any:``."""
    return ":" not in inner or inner.startswith(_ANY)


def terms_and_sigla(text):
    """The terms and the sigla of the text, each as the text writes it, and a siglum without its
    signs, such as ``any:מ״ג``: two sets."""
    found_terms, found_sigla = set(), set()
    for piece in _TOKEN_RE.split(_with_letters_marked(text)):
        inner = _text_inside(piece)
        if inner is not None:
            inner_terms, inner_sigla = terms_and_sigla(inner)
            found_terms |= inner_terms
            found_sigla |= inner_sigla
        elif piece.startswith("$"):
            found_terms.add(piece)
        elif piece.startswith("{") and _is_siglum(piece[1:-1]):
            found_sigla.add(piece[1:-1].rstrip("".join(SIGNS)))
    # A sign that stands by itself leaves an empty siglum.
    return found_terms, found_sigla - {""}


def hovers(siglum):
    """What a siglum stands for, in Hebrew and in English.  The siglum is as terms_and_sigla gives
    it, such as ``ל`` or ``any:מ״ג``."""
    siglum = gershayim.true_in(siglum)
    if not siglum.startswith(_ANY):
        return sigla.hovers(siglum)
    letters = siglum.removeprefix(_ANY)
    if letters not in _ANY_PRINTING:
        raise ValueError(f"{letters!r} is not in doc_note_english._ANY_PRINTING")
    return _ANY_PRINTING[letters]


def _text_inside(piece):
    """The text inside a correction, a right-to-left item, an addition, a link, bold or italics,
    which may have constructs of its own, or None for another piece."""
    for pattern, group in (
        (_CORRECTED_RE, "text"),
        (_RTL_RE, "text"),
        (_ADDED_RE, "text"),
        (_LINK_RE, "label"),
        (_BOLD_RE, "text"),
        (_ITALICS_RE, "text"),
    ):
        if match := pattern.fullmatch(piece):
            return match[group]
    return None


def _with_letters_marked(text):
    return _SET_APART_RE.sub(lambda m: f"{_WAYS[m[1]]}{m[2]}{_CLOSER}", text)


def _rendered(piece):
    if piece.startswith("$"):
        return [_term(piece)]
    if match := _CORRECTED_RE.fullmatch(piece):
        return [corrected(_elements(match["text"]), match["note"])]
    if match := _RTL_RE.fullmatch(piece):
        return [mb_html.bdi(_elements(match["text"]), {"dir": "rtl"})]
    if match := _ADDED_RE.fullmatch(piece):
        return [added(["[", *_elements(match["text"]), "]"])]
    if match := _LINK_RE.fullmatch(piece):
        return [mb_html.anchor_h(_elements(match["label"]), match["href"])]
    if match := _BOLD_RE.fullmatch(piece):
        return [mb_html.bold(_elements(match["text"]))]
    if match := _ITALICS_RE.fullmatch(piece):
        return [mb_html.emphasis(_elements(match["text"]))]
    if piece.startswith("{"):
        inner = piece[1:-1]
        if _is_siglum(inner):
            return _siglum(inner)
        kind, _colon, quoted = inner.partition(":")
        quoted = _letters(gershayim.true_in(quoted))
        if kind == "h":
            return [author.unpointed(quoted)]
        if kind == "q":
            return [author.hbo(quoted, {"dir": "rtl"})]
        raise ValueError(f"an unknown construct: {piece!r}")
    return _plain(piece)


def _term(key):
    if key not in terms.HEBREW:
        raise ValueError(f"no term {key!r} in mam_intro/terms.py")
    return explained(author.unpointed(terms.HEBREW[key]), terms.hover(key))


def _siglum(text):
    match = _SIGLUM_RE.fullmatch(gershayim.true_in(text))
    if not (match and text):
        raise ValueError(f"not a siglum: {text!r}")
    signs = [explained(sign, SIGNS[sign]) for sign in match["signs"]]
    siglum = match["siglum"]
    if not siglum:
        return signs
    _hebrew, english = hovers(siglum)
    siglum = siglum.removeprefix(_ANY)
    # A line that began with what follows the hyphen would seem to name another source.
    attr = {"style": "white-space: nowrap"} if "-" in siglum else None
    return [explained(author.unpointed(siglum, attr), english), *signs]


def _letters(quoted):
    """Quoted Hebrew as contents, with the letters that it sets apart in an element each."""
    if not _APART_RE.search(quoted):
        return quoted
    parts = _APART_RE.split(quoted)
    out = [parts[0]] if parts[0] else []
    for way, letters, after in zip(parts[1::3], parts[2::3], parts[3::3]):
        out.append(mb_html.span(letters, {"class": _CLASSES[way]}))
        if after:
            out.append(after)
    return out


def _plain(text):
    if "''" in text:
        raise ValueError(f"quote marks of italics or bold that do not match: {text!r}")
    plain = _APART_RE.sub(r"\2", text)
    _check_no_bare_term(plain)
    # Where each character of plain stands in the text.
    places = [i for i, char in enumerate(text) if char not in _OPENERS + _CLOSER]
    out = []
    end = 0
    for match in markup.PHRASE_RE.finditer(plain):
        if not markup.is_pointed(match[0]):
            raise ValueError(f"unpointed Hebrew in no construct: {match[0]!r}")
        start, stop = places[match.start()], places[match.end() - 1] + 1
        while start and text[start - 1] in _OPENERS:
            start -= 1
        while text[stop : stop + 1] == _CLOSER:
            stop += 1
        out.extend(_explained_names(text[end:start]))
        out.append(author.hbo(_letters(text[start:stop])))
        end = stop
    out.extend(_explained_names(text[end:]))
    return out


def _explained_names(text):
    """Text with no Hebrew in it, with the hovers of the printed tradition and of NAMES."""
    if match := _HEBREW_RE.search(text):
        raise ValueError(f"Hebrew in no construct: {match[0]!r} in {text!r}")
    out = []
    for index, piece in enumerate(_NAME_RE.split(text)):
        if index % 2:
            out.append(explained(piece, NAMES[piece]))
        else:
            out.extend(printed_tradition.explain(piece))
    return out


def _check_no_bare_term(text):
    if match := _BARE_TERM_RE.search(_TITLES_RE.sub("", text)):
        raise ValueError(f"{match[0]!r} stands bare; write it with a $: {text!r}")


def _bare_term_re():
    spellings = {terms.romanized(key) for key in terms.HEBREW}
    spellings |= {key[1:].replace("_", " ") for key in terms.HEBREW}
    longest_first = sorted(spellings, key=len, reverse=True)
    alternatives = "|".join(map(re.escape, longest_first))
    return re.compile(rf"\b(?:{alternatives})s?\b", re.IGNORECASE)


_BARE_TERM_RE = _bare_term_re()
