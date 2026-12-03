"""Calculate transient display inputs from the marked public projection."""

from mb_cmn import hebrew_letters as hl, hebrew_punctuation as hpu
from mb_cmn.silluq_before_meteg import validate_silluq_before_meteg
from phonetic_mam import display_projection, display_schema
from phonetic_mam.compute import transcription_of_sod
from phonetic_mam.core import distinguished, dtx_struct, sas_from_phrase

_REQUIRE = display_schema.require


def build_book(book, verses, untanglers):
    """Compute a book and retain only the display inputs for the public release."""
    context = dtx_struct.make_context(untanglers)
    display_verses = []
    for bcvt, verse, annotations in verses:
        dtx = dtx_struct.mk_dtx_with_bcvt(context, bcvt)
        _require_verse_annotations(verse["elements"], annotations, bcvt)
        elements = []
        for element in verse["elements"]:
            elements.extend(_element(element, dtx, annotations))
        display_verses.append({**verse, "elements": elements})
    return {
        "schema": display_projection.ADAPTER_SCHEMA,
        "book": book,
        "verses": display_verses,
    }


def _element(element, context, annotations):
    kind = element["kind"]
    if kind == "text":
        return _phrase(element["text"], context, annotations)
    if kind == "layout":
        return [element]
    if kind == "qamats":
        return [
            {
                "kind": "qamats",
                "first": _qamats(element["first"], context, annotations, "qamats-dal"),
                "second": _qamats(
                    element["second"], context, annotations, "qamats-sam"
                ),
            }
        ]
    raise display_schema.PublicReleaseError(f"unknown marked element kind {kind!r}")


def _qamats(text, context, annotations, reading):
    elements = _phrase(text, context, annotations, reading)
    _REQUIRE(1 <= len(elements) <= 2, "qamats calculation shape")
    if len(elements) == 1 and elements[0]["kind"] == "dualcant":
        return elements[0]
    _REQUIRE(
        all(element["kind"] == "word" for element in elements), "mixed qamats reading"
    )
    return elements


def _phrase(text, context, annotations, qamats=None):
    dtx = dtx_struct.mk_dtx_with_qamats(context, qamats)
    # The display does not use the edition census.
    dtx = dtx_struct.suppress_edition_census(dtx)
    if annotations:
        dtx["dtx-silluq-before-meteg"] = _phrase_annotations(
            text, annotations, dtx_struct.get_bcvt(dtx)
        )
    return [
        _display_element(sod, transcription_of_sod(sod))
        for sod in sas_from_phrase.list_of_sods_from_phrase(dtx, text)
        if sod is not None
    ]


def _word(sas, transcriptions):
    eudl = sas["sas-eudlcw"]
    repeated = eudl["eudlcw-repeated"]
    full = eudl["eudlcw-fva"][0]
    hebrew = repeated[0] if repeated else full
    _REQUIRE(
        hebrew == distinguished.to_generic_points(full), "generic display form differs"
    )
    return {"kind": "word", "hebrew": hebrew, "transcriptions": transcriptions}


def _display_element(sod, transcriptions):
    if sas_from_phrase.is_sas(sod):
        return _word(sod, transcriptions)
    return {
        "kind": "dualcant",
        "first": [
            _word(sas, text)
            for sas, text in zip(
                sod["sasdc-ot-alef"], transcriptions["alef"], strict=True
            )
        ],
        "second": [
            _word(sas, text)
            for sas, text in zip(
                sod["sasdc-ot-bet"], transcriptions["bet"], strict=True
            )
        ],
    }


def _count_annotation(phrase, record, bcvt):
    scaffold = record["letters-with-silluq"]
    skeleton = hl.letters(scaffold)
    count = 0
    for word in phrase.split():
        atoms = word.replace(hpu.NU_GMAQ, hpu.MAQ).split(hpu.MAQ)
        for index, atom in enumerate(atoms):
            if hl.letters(atom) == skeleton:
                _REQUIRE(
                    index == len(atoms) - 1 and atom.endswith(hpu.SOPA),
                    f"{bcvt}: annotated silluq is not verse-final",
                )
                text = distinguished.to_generic_points(atom.removesuffix(hpu.SOPA))
                validate_silluq_before_meteg(text, scaffold, str(bcvt))
                count += 1
    return count


def _require_verse_annotations(elements, annotations, bcvt):
    if not annotations:
        return
    _REQUIRE(
        len({hl.letters(record["letters-with-silluq"]) for record in annotations})
        == len(annotations),
        f"{bcvt}: duplicate silluq-before-meteg annotation",
    )
    phrases = [
        element["first"] if element["kind"] == "qamats" else element["text"]
        for element in elements
        if element["kind"] in {"qamats", "text"}
    ]
    for record in annotations:
        count = sum(_count_annotation(phrase, record, bcvt) for phrase in phrases)
        _REQUIRE(count == 1, f"{bcvt}: silluq annotation has no unique edition atom")


def _phrase_annotations(phrase, annotations, bcvt):
    selected = []
    for record in annotations:
        count = _count_annotation(phrase, record, bcvt)
        _REQUIRE(count <= 1, f"{bcvt}: silluq annotation has no unique phrase atom")
        if count:
            selected.append(record)
    return selected
