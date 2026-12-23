"""The English of one of MAM's documentation notes, as HTML elements.

Several of the site's pages show a single note, or a part of one, in English.  Ben's policy of
2026-12-22 for that English is in doc/english-translation-decisions.md: technical terms are in
unpointed Hebrew with a transliteration on hover, and sigla stand as in the Hebrew with an
English explanation on hover.  The terms and the sigla come from the tables of the English
edition of MAM's introduction, mam_intro/terms.py and mam_intro/sigla.py, so that the notes and
the introduction cannot disagree.

THE TEXT.  An English text has these constructs, and raises on Hebrew outside them:

* ``$merkha`` is a term of terms.HEBREW;
* ``{ל}``, ``{ש1?}`` and ``{כתי"ל}`` are sigla of sigla.EXPANSIONS.  The signs ? and !, which may
  follow a siglum, have hovers of their own.  ``{!}`` is a sign that follows something else, such
  as a source whose name is translated;
* ``{h:ת}`` and ``{h:בנהר פרת}`` are other unpointed Hebrew, one letter or more;
* a pointed word, or several with spaces or a paseq between them, stands bare.  ``{q:...}`` is
  for a quotation that has something else in it, such as brackets;
* ``''...''`` is in italics, as the title of a book is;
* an abbreviation may have an ASCII double quote for its gershayim, as in the introduction's files.

A term's transliteration in the text raises too, so that no term is left unconverted.
"the printed tradition" gets the hover of printed_tradition.py.

THE NOTATION OF THE NOTES.  An equals sign says what a source has.  A note that opens with one
has MAM itself before it, so its English opens with "MAM = ".
"""

import re

from mam_intro import gershayim, markup, sigla, terms
from mb_author import author
from mb_misc import mb_html, printed_tradition

_TERM_RE = r"\$[a-z]\w*"
_TOKEN_RE = re.compile(rf"(\{{[^{{}}]*\}}|{_TERM_RE}|''.*?'')")
_SIGLUM_RE = re.compile(r"(?P<siglum>[^?!]*)(?P<signs>[?!]*)")
_HEBREW_RE = re.compile("[\u0590-\u05ff\ufb1d-\ufb4f]")
_SIGNS = {
    "?": "a sign of doubt: this is not certain",
    "!": "a sign of surprise: this is unexpected",
}
# A title that has a term's word in it.
_TITLES_RE = re.compile("Mishneh Torah")


def translation(text, hebrew):
    """The elements of the text, which translates hebrew, once its quotations are checked."""
    check_quotations(text, hebrew)
    return elements(text)


def elements(text):
    """The text as an element's contents: a list of strings and of mb_html's elements."""
    return [x for piece in _TOKEN_RE.split(text) if piece for x in _rendered(piece)]


def html(text):
    """The text as a string of HTML."""
    return mb_html.el_to_str_for_sef(mb_html.span(elements(text)))[6:-7]


def check_quotations(text, hebrew):
    """Raise unless each siglum, with its signs, and each other piece of Hebrew in the text,
    terms apart, is in hebrew too, the Hebrew that the text translates."""
    hebrew = gershayim.true_in(hebrew)
    for piece in _TOKEN_RE.split(text):
        for quoted in _quoted(piece):
            if gershayim.true_in(quoted) not in hebrew:
                raise ValueError(f"{quoted!r} is not in the Hebrew {hebrew!r}")


def _quoted(piece):
    if piece.startswith("''"):
        return []
    if not piece.startswith("{"):
        return [m[0] for m in markup.PHRASE_RE.finditer(piece)]
    kind, colon, quoted = piece[1:-1].partition(":")
    return [quoted if colon else kind]


def _rendered(piece):
    if piece.startswith("$"):
        return [_term(piece)]
    if piece.startswith("''"):
        return [mb_html.emphasis(elements(piece[2:-2]))]
    if piece.startswith("{"):
        kind, colon, quoted = piece[1:-1].partition(":")
        if not colon:
            return _siglum(kind)
        quoted = gershayim.true_in(quoted)
        if kind == "h":
            return [author.unpointed(quoted)]
        if kind == "q":
            return [author.hbo(quoted, {"dir": "rtl"})]
        raise ValueError(f"an unknown construct: {piece!r}")
    return _plain(piece)


def _term(key):
    if key not in terms.HEBREW:
        raise ValueError(f"no term {key!r} in mam_intro/terms.py")
    return _explained(author.unpointed(terms.HEBREW[key]), terms.romanized(key))


def _siglum(text):
    match = _SIGLUM_RE.fullmatch(gershayim.true_in(text))
    if not (match and text):
        raise ValueError(f"not a siglum: {text!r}")
    signs = [_explained(sign, _SIGNS[sign]) for sign in match["signs"]]
    siglum = match["siglum"]
    if not siglum:
        return signs
    if siglum not in sigla.EXPANSIONS:
        raise ValueError(f"no siglum {siglum!r} in mam_intro/sigla.py")
    _hebrew, english = sigla.EXPANSIONS[siglum]
    # A line that began with what follows the hyphen would seem to name another source.
    attr = {"style": "white-space: nowrap"} if "-" in siglum else None
    return [_explained(author.unpointed(siglum, attr), english), *signs]


def _plain(text):
    _check_no_bare_term(text)
    out = []
    end = 0
    for match in markup.PHRASE_RE.finditer(text):
        if not markup.is_pointed(match[0]):
            raise ValueError(f"unpointed Hebrew in no construct: {match[0]!r}")
        out.extend(_explained_tradition(text[end : match.start()]))
        out.append(author.hbo(match[0]))
        end = match.end()
    out.extend(_explained_tradition(text[end:]))
    return out


def _explained_tradition(text):
    if match := _HEBREW_RE.search(text):
        raise ValueError(f"Hebrew in no construct: {match[0]!r} in {text!r}")
    return printed_tradition.explain(text)


def _explained(contents, explanation):
    attr = {"class": printed_tradition.CLASS, "title": explanation}
    return mb_html.abbr(contents, attr)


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
