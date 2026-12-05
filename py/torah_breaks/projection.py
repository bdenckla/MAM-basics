"""The MAM-parsed-plus streams addressed by the Torah break sidecar."""

from dataclasses import dataclass, replace
from enum import Enum
import re

from mb_cmn import bib_locales as locales, paths, template_names
from mb_cmn import read_books_from_mam_parsed_plus as parsed_plus

_BOOKS = (
    locales.BK_GENESIS,
    locales.BK_EXODUS,
    locales.BK_LEVIT,
    locales.BK_NUMBERS,
    locales.BK_DEUTER,
)

_NUN = "\N{HEBREW PUNCTUATION NUN HAFUKHA}"
_MAQAF = "\N{HEBREW PUNCTUATION MAQAF}"
_PASEQ = "\N{DOUBLE VERTICAL LINE}"
_LEGARMEH = "\N{HEBREW PUNCTUATION PASEQ}"
_SOF_PASUQ = "\N{HEBREW PUNCTUATION SOF PASUQ}"
_SEPARATORS = _MAQAF + _PASEQ + _LEGARMEH + _SOF_PASUQ + " "
_SPLIT = re.compile(f"([{_SEPARATORS}]+)")
_UNPOINT = re.compile(f"[^א-ת{_MAQAF}{_NUN} ]")
_LETTER = re.compile("[א-ת]")


class Gap(Enum):
    """A MAM division or song-spacing marker, in the text's reading order."""

    PETUHAH = "petuhah"
    SETUMAH = "setumah"
    NARROW_SETUMAH = "narrow-setumah"
    SONG = "mam-song-gap"


_GAPS = {
    "פפ": Gap.PETUHAH,
    "סס": Gap.SETUMAH,
    "ססס": Gap.NARROW_SETUMAH,
    "מ:ששש": Gap.SONG,
    "ר3": Gap.SONG,
    "ר4": Gap.SONG,
}
_NO_DIVISION = {
    "מ:ספר חדש",
    template_names.NO_PAR_AT_STA_OF_CHAP21,
    template_names.NO_PAR_AT_STA_OF_CHAP03,
    template_names.NO_PAR_AT_STA_OF_WEEKLY,
}
_BODY_PARAM_1 = {
    "נוסח",
    template_names.SCRDFF_TAR,
    template_names.SLH_WORD,
    template_names.SILLUQ_BEFORE_METEG,
    "מ:אות-ק",
    "מ:אות-ג",
    "מודגש",
}
_TRUE_PAIR = {"כו״ק", "קו״כ", "מ:כו״ק מיוחד"}

Address = tuple[int, int, int, int]
Piece = str | Gap


@dataclass(frozen=True)
class Token:
    """An atom or inverted nun, with its adjoining punctuation and gaps."""

    address: Address
    text: str
    before: tuple[Piece, ...]
    after: tuple[Piece, ...]


def _division(element):
    if element == "__":
        return
    params = template_names.validate_current_plus_template(element)
    name = element["tmpl_name"]
    if name in {"נוסח", template_names.SCRDFF_TAR}:
        yield from _division(params["1"])
    elif name in _GAPS:
        yield _GAPS[name]
    elif name not in _NO_DIVISION:
        raise ValueError(f"Unclassified Torah division {name!r}")


def _qere_maqaf_ends_ketiv_atom(qere):
    """Say whether the qere-maqaf rule applies to a ketiv/qere template.

    The rule: when a ketiv/qere template's qere parameter ends in a maqaf, the ketiv
    reading also ends an atom at the end of the template. Such a qere joins the text
    that follows the template, but the ketiv parameter has no maqaf to divide it from
    that text, so without the rule the ketiv would join two of the scroll's atoms into
    one token. The ketiv gets a space after the template, so the text that follows
    starts a new ketiv atom, as it does in the scroll. In the Torah the rule applies
    only at Numbers 23:13.
    """
    *_, last = _body(qere, "qere")
    return isinstance(last, str) and last.endswith(_MAQAF)


def _body(value, reading):
    if isinstance(value, str):
        yield value
        return
    elements = value if isinstance(value, (list, tuple)) else (value,)
    if not elements:
        raise ValueError("Empty Torah body parameter")
    for element in elements:
        if isinstance(element, str):
            yield element
            continue
        params = template_names.validate_current_plus_template(element)
        name = element["tmpl_name"]
        atom_end = False
        if name in _BODY_PARAM_1:
            key = "1"
        elif name in _TRUE_PAIR:
            key = "1" if reading == "ketiv" else "2"
            atom_end = reading == "ketiv" and _qere_maqaf_ends_ketiv_atom(params["2"])
        elif name == template_names.TRIVIAL_QERE:
            key = "2" if reading == "ketiv" else "3"
            atom_end = reading == "ketiv" and _qere_maqaf_ends_ketiv_atom(params["3"])
        elif name == template_names.DUAL_CANTILLATION:
            key = "ב"
        elif name == template_names.QAMATS_VARIANT:
            key = "ד"
        elif name in template_names.STRESS_HELPER_TMPL_NAMES:
            key = "1"
        elif name in _GAPS:
            yield _GAPS[name]
            continue
        elif name == template_names.INVERTED_NUN:
            if params["1"] != _NUN:
                raise ValueError(f"Invalid inverted nun {element!r}")
            yield _NUN
            continue
        elif name in {"מ:פסק", "מ:לגרמיה-2"}:
            yield _PASEQ if name == "מ:פסק" else _LEGARMEH + " "
            continue
        else:
            raise ValueError(f"Unclassified Torah Scripture template {name!r}")
        yield from _body(params[key], reading)
        if atom_end:
            yield " "


def _units(pieces, reading):
    for piece in pieces:
        if isinstance(piece, Gap) or piece == _NUN:
            yield piece
            continue
        if reading == "ketiv":
            piece = _UNPOINT.sub("", piece.replace(_PASEQ, " "))
        yield from filter(None, _SPLIT.split(piece))


def _tokenize(pieces, reading, reference):
    tokens = []
    before, body, after = [], [], []

    def flush():
        if body:
            text = "".join(body)
            if text != _NUN and not _LETTER.search(text):
                raise ValueError(f"Token lacks Hebrew letters at {reference}: {text!r}")
            tokens.append(
                Token((*reference, len(tokens) + 1), text, tuple(before), tuple(after))
            )
            before.clear()
            body.clear()
            after.clear()

    for unit in _units(pieces, reading):
        if isinstance(unit, Gap) or unit.isspace():
            flush()
            before.append(unit)
        elif unit == _NUN:
            flush()
            body.append(unit)
            flush()
        elif unit[0] in _SEPARATORS:
            if body:
                after.append(unit)
            elif tokens and not before:
                last = tokens[-1]
                tokens[-1] = replace(last, after=(*last.after, unit))
            else:
                before.append(unit)
        else:
            if after:
                flush()
            body.append(unit)
    flush()
    if not tokens:
        raise ValueError(f"Empty Torah verse at {reference}")
    if before:
        last = tokens[-1]
        tokens[-1] = replace(last, after=(*last.after, *before))
    return tokens


def read_torah(mam_parsed_dir=None):
    """Read tokens in canonical order from a MAM-parsed directory."""
    directory = paths.mam_parsed_dir() if mam_parsed_dir is None else mam_parsed_dir
    streams = {"ketiv": [], "qere": []}
    for book_number, book in enumerate(_BOOKS, 1):
        books = parsed_plus.read_parsed_plus_bk24(locales.bk24id(book), str(directory))
        verses = books[book]["verses_plus"]
        if not verses:
            raise ValueError(f"No verses for Torah book {book_number}")
        for bcvt, row in sorted(verses.items()):
            _, chapter, verse = locales.bcvt_get_bcv_triple(bcvt)
            divisions = tuple(gap for element in row.CP for gap in _division(element))
            reference = book_number, chapter, verse
            for reading, output in streams.items():
                pieces = (*divisions, *_body(row.EP, reading))
                output.extend(_tokenize(pieces, reading, reference))
    return streams
