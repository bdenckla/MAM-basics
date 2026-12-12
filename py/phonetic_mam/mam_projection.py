"""Make each verse's projected text for Phonetic MAM from MAM-parsed plus.

The projected text has one word wherever MAM's data records more than one,
except at a qamats template, whose two pointings it keeps.
"""

from mb_cmn import bib_locales, hebrew_accents as ha, hebrew_punctuation as hpu
from mb_cmn import read_books_from_mam_parsed_plus as parsed_plus
from mb_cmn import paths, str_defs, template_names, uni_denorm, ws_tmpl2
from mb_cmn.my_utils import first_and_only_and_str
from mb_cmn.shrink import shrink, shrappend, shrextend
from phonetic_mam import display_schema

_REQUIRE = display_schema.require
_QAMATS = template_names.QAMATS_VARIANT
_LAYOUT = {key: key for key in display_schema.LAYOUT_MARKERS} | {"מ:ששש": "ססס"}
COMBINED = "כפול"
CANTILLATIONS = ("א", "ב")
_KEPT_PARAMS = {
    "נוסח": "1",
    "מ:אות-ק": "1",
    "מ:אות-ג": "1",
    "מ:אות תלויה": "1",
    template_names.DUAL_CANTILLATION: COMBINED,
    template_names.INVERTED_NUN: "1",
    template_names.SCRDFF_TAR: "1",
    template_names.SLH_WORD: "1",
    template_names.TRIVIAL_QERE: "1",
    "כו״ק": "2",
    "קו״כ": "2",
    "מ:כו״ק מיוחד": "2",
}
_DROP = frozenset(
    {
        "מ:ספר חדש",
        "מ:רווח בתרי עשר בפסוק הראשון",
        "מ:רווח לספר בתהלים בפסוק הראשון",
        template_names.NO_PAR_AT_STA_OF_CHAP21,
        template_names.NO_PAR_AT_STA_OF_CHAP03,
        template_names.NO_PAR_AT_STA_OF_WEEKLY,
    }
)
_SPACE_IF_NONFINAL = frozenset({"ר1", "ר4"})
_KETIV_ONLY = "כתיב ולא קרי"
_QERE_ONLY = "קרי ולא כתיב"
_QAMATS_WITH_CGJ = "כׇּ֥ל" + hpu.NU_GMAQ


def iter_books(book_ids=None, mam_parsed_dir=None):
    """Yield one book number and its plus verses, grouped by source file."""
    directory = paths.mam_parsed_dir() if mam_parsed_dir is None else mam_parsed_dir
    books = {}
    for book in bib_locales.ALL_BK39_IDS if book_ids is None else book_ids:
        if book not in books:
            books = parsed_plus.read_parsed_plus_bk24(
                bib_locales.bk24id(book), str(directory)
            )
        yield book, books.pop(book)["verses_plus"]


def project_verse(bcvt, row, *, cantillation=COMBINED):
    """Select Scripture and layout from C and E, and retain verse annotations.

    At the dual-cantillation template the projection takes the parameter that
    cantillation names: COMBINED, the combined text, or one of CANTILLATIONS.
    """
    _REQUIRE(
        cantillation in (COMBINED, *CANTILLATIONS),
        f"unknown dual-cantillation parameter {cantillation!r}",
    )
    kept = _KEPT_PARAMS | {template_names.DUAL_CANTILLATION: cantillation}
    annotations = []
    parts = _select(row.CP, None, kept)
    shrextend(parts, _select(row.EP, annotations, kept))
    elements = _finish(parts)
    if elements and elements[0]["kind"] == "text":
        text = elements[0]["text"].removeprefix(" ")
        if text:
            elements[0]["text"] = text
        else:
            elements.pop(0)
    _, chapter, number = bib_locales.bcvt_get_bcv_triple(bcvt)
    return {"chapter": chapter, "number": number, "elements": elements}, annotations


def _select(sequence, annotations, kept):
    return shrink(
        [
            part
            for element in sequence
            for part in _select_element(element, annotations, kept)
        ]
    )


def _select_element(element, annotations, kept):
    if isinstance(element, str):
        if annotations is None and element == "__":
            return []
        if annotations is not None and element == hpu.NUN_HAF + "__":
            return [" "]
        text = uni_denorm.give_std_mark_order(element)
        return [
            text.replace(hpu.UPDOT, "")
            .replace(hpu.NUN_HAF + " ", "")
            .replace(hpu.NUN_HAF, "")
        ]

    template_names.validate_current_plus_template(element)
    name = ws_tmpl2.template_name(element)
    if name in kept:
        return _select(
            ws_tmpl2.template_param_val(element, kept[name]), annotations, kept
        )
    if name in template_names.STRESS_HELPER_TMPL_NAMES:
        sequence = ws_tmpl2.template_param_val(element, "2")
        _REQUIRE(bool(sequence), f"empty stress-helper parameter 2 in {name!r}")
        return _select(sequence, annotations, kept)
    if name in _LAYOUT:
        return [{"kind": "layout", "label": _LAYOUT[name]}]
    if name in _DROP:
        return []
    if name in _SPACE_IF_NONFINAL or name == _KETIV_ONLY:
        return [element]
    if name in {"ר0", "ר2", "ר3"}:
        return [{"kind": "space"}]
    if name == "מ:מקף אפור":
        return [hpu.NU_GMAQ]
    if name == "מ:לגרמיה-2":
        return [hpu.PASOLEG]
    if name == _QAMATS:
        first, second = (
            _qamats_text(ws_tmpl2.template_param_val(element, key), annotations, kept)
            for key in ("ד", "ס")
        )
        # Preserve the grapheme joiner used in this qamats alternative.
        if first == _QAMATS_WITH_CGJ:
            first = first.replace(ha.MER, str_defs.CGJ + ha.MER)
        return [{"kind": "qamats", "first": first, "second": second}]
    if name == _QERE_ONLY:
        text = first_and_only_and_str(
            _select(ws_tmpl2.template_param_val(element, "1"), annotations, kept)
        )
        _REQUIRE(text.startswith("[") and text.endswith("]"), "expected bracketed qere")
        return [text[1:-1]]
    if name == template_names.SILLUQ_BEFORE_METEG:
        text, scaffold = (
            first_and_only_and_str(ws_tmpl2.template_param_val(element, key))
            for key in ("1", "2")
        )
        if annotations is not None:
            annotations.append({"text": text, "letters-with-silluq": scaffold})
        return _select([text], annotations, kept)
    raise display_schema.PublicReleaseError(f"no Phonetic MAM projection for {name!r}")


def _qamats_text(sequence, annotations, kept):
    elements = _finish(_select(sequence, annotations, kept))
    element = first_and_only_and_str(
        [element["text"] for element in elements if element["kind"] == "text"]
    )
    _REQUIRE(len(elements) == 1, "qamats alternative must be singleton text")
    return element


def _finish(parts):
    """Resolve spacing across layout, omitted ketiv and qamats alternatives."""
    finished = []
    for index, part in enumerate(parts):
        previous = parts[index - 1] if index else None
        if isinstance(part, str):
            if isinstance(previous, dict):
                if previous.get("kind") == "qamats" and not part.startswith(" "):
                    # Punctuation or attached text after the template enters both readings.
                    suffix, sep, rest = part.partition(" ")
                    finished[-1] = {
                        **previous,
                        "first": previous["first"] + suffix,
                        "second": previous["second"] + suffix,
                    }
                    part = sep + rest
                elif (
                    previous.get("label") in {"סס", "ססס", "פפ", "פפפ"}
                    or previous.get("tmpl_name") == _KETIV_ONLY
                ):
                    part = part.removeprefix(" ")
            shrappend(finished, part)
        elif part.get("kind") in {"layout", "qamats"}:
            finished.append(part)
        elif part.get("kind") == "space" or (
            part.get("tmpl_name") in _SPACE_IF_NONFINAL and index + 1 < len(parts)
        ):
            shrappend(finished, " ")
        elif part.get("tmpl_name") not in _SPACE_IF_NONFINAL | {_KETIV_ONLY}:
            raise display_schema.PublicReleaseError("unknown projected sequence part")
    return [
        (
            {"kind": "text", "text": part.replace("  ", " ")}
            if isinstance(part, str)
            else part
        )
        for part in finished
    ]
