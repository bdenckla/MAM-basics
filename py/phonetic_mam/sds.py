"""Supply both shewa and dagesh distinctions in a projected MAM verse.

Copy this module by itself. See doc/phonetic-mam-sds.md for the interface.
SPDX-License-Identifier: GPL-3.0-only
"""

from dataclasses import dataclass
import re
import unicodedata

SHEVA = "\N{HEBREW POINT SHEVA}"
SHEVA_NA = "\U000005c8"  # HEBREW POINT SHEVA NA MUDGASH
DAGESH = "\N{HEBREW POINT DAGESH OR MAPIQ}"
DAGESH_XAZAQ = "\U000005c9"  # HEBREW POINT DAGESH HAZAQ MUDGASH
VAV = "\N{HEBREW LETTER VAV}"
BGDKPT = frozenset(
    "\N{HEBREW LETTER BET}\N{HEBREW LETTER GIMEL}\N{HEBREW LETTER DALET}"
    "\N{HEBREW LETTER KAF}\N{HEBREW LETTER FINAL KAF}\N{HEBREW LETTER PE}"
    "\N{HEBREW LETTER FINAL PE}\N{HEBREW LETTER TAV}"
)
HE_ALEF = frozenset("\N{HEBREW LETTER HE}\N{HEBREW LETTER ALEF}")
TETRAGRAM = (
    "\N{HEBREW LETTER YOD}\N{HEBREW LETTER HE}"
    "\N{HEBREW LETTER VAV}\N{HEBREW LETTER HE}"
)
_FOLD = str.maketrans({SHEVA_NA: SHEVA, DAGESH_XAZAQ: DAGESH})


_MAQAF = "\N{HEBREW PUNCTUATION MAQAF}"
_GRAY_MAQAF = "~"
LAYOUT_MARKERS = ("מ:פסק", "סס", "פפ", "ססס", "פפפ")
READINGS = ("edition", "cant-combined", "qamats-sam")
_SPLIT = re.compile(f"([ {_MAQAF}{_GRAY_MAQAF}])")
_KEEP = frozenset(chr(code) for code in range(0x05B0, 0x05BE)) | frozenset(
    "\N{HEBREW POINT SHIN DOT}\N{HEBREW POINT SIN DOT}"
    "\N{HEBREW POINT QAMATS QATAN}\N{HEBREW POINT JUDEO-SPANISH VARIKA}"
    + SHEVA_NA
    + DAGESH_XAZAQ
)
_DROP = frozenset(chr(code) for code in range(0x0591, 0x05B0)) | frozenset(
    "\N{HEBREW POINT RAFE}\N{HEBREW PUNCTUATION MAQAF}"
    "\N{HEBREW PUNCTUATION PASEQ}\N{HEBREW PUNCTUATION SOF PASUQ}"
    "\N{HEBREW PUNCTUATION NUN HAFUKHA}\N{HEBREW MARK UPPER DOT}"
    "\N{HEBREW MARK LOWER DOT}\N{COMBINING GRAPHEME JOINER} " + _GRAY_MAQAF
)

_ORDER_CLUSTER = re.compile(
    f"([\N{HEBREW LETTER ALEF}-\N{HEBREW LETTER TAV}])" f"([{''.join(sorted(_KEEP))}]*)"
)
_MARK_PRIORITY = {
    "\N{HEBREW POINT SHIN DOT}": 0,
    "\N{HEBREW POINT SIN DOT}": 1,
    DAGESH: 2,
    DAGESH_XAZAQ: 2,
}


class SDSError(ValueError):
    """A projected verse or sidecar entry is incompatible with SDS."""


def _require(condition, message):
    if not condition:
        raise SDSError(message)


def _order_cluster(match):
    letter, marks = match.groups()
    return letter + "".join(sorted(marks, key=lambda mark: _MARK_PRIORITY.get(mark, 3)))


def reduce_form(text):
    """Keep exactly the approved dependencies; reject an unclassified code point."""
    result = []
    for char in text:
        if is_letter(char) or char in _KEEP:
            result.append(char)
        elif char not in _DROP:
            raise _unknown_character(char)
    return _ORDER_CLUSTER.sub(_order_cluster, "".join(result))


def _keys(value, names, where):
    _require(
        isinstance(value, dict) and set(value) == set(names),
        f"{where}: unknown or missing fields",
    )


def _positive(value):
    return type(value) is int and value > 0


def validate_entry(entry, *, book=None):
    """Check the closed sidecar entry shape and its complete marked form."""
    _keys(entry, ("chapter", "verse", "reading", "atom", "form"), "sidecar entry")
    _require(
        all(_positive(entry[key]) for key in ("chapter", "verse", "atom")),
        "invalid sidecar position",
    )
    _require(entry["reading"] in READINGS, "unknown sidecar reading")
    where = entry_place(book, entry)
    form = entry["form"]
    _require(isinstance(form, str) and bool(form), f"{where}: missing sidecar form")
    _require(
        is_letter(form[0]) and reduce_form(form) == form,
        f"{where}: sidecar form {form!r} is outside the dependency set or MAM-normal order",
    )
    _require(
        all(
            sum(char in (SHEVA, SHEVA_NA) for char in cluster) <= 1
            and sum(char in (DAGESH, DAGESH_XAZAQ) for char in cluster) <= 1
            for cluster in clusters(form)
        ),
        f"{where}: duplicate shewa or dot in sidecar form {form!r}",
    )
    _require(
        bool(exception_reasons(form)), f"{where}: redundant sidecar entry {form!r}"
    )


def is_letter(char):
    """Whether a code point is a Hebrew letter, including a final letter."""
    return "\N{HEBREW LETTER ALEF}" <= char <= "\N{HEBREW LETTER TAV}"


def clusters(atom):
    """Each letter with its following marks; retain any leading punctuation."""
    result = []
    for char in atom:
        if is_letter(char) or not result:
            result.append(char)
        else:
            result[-1] += char
    return result


def fold(atom):
    """The generic spelling, with both distinctions folded to ordinary points."""
    return atom.translate(_FOLD)


def apply_rules(atom):
    """Mark generic text by 2B and R1 to R4, preserving all unrelated code points.

    A shewa on the initial letter is vocal. An interior shewa is vocal on a
    dotted letter or after a letter with a shewa. The remaining shewas rest;
    all shewas rest in an atom whose letters end in the Tetragrammaton.
    A begadkefat dot is qal initially or after a letter with a shewa, and
    ḥazaq otherwise. A dot outside begadkefat, vav, he and alef is ḥazaq.
    """
    if atom != fold(atom):
        raise SDSError("shewa/dagesh rules require generic text")
    parts = clusters(atom)
    tetra = "".join(char for char in atom if is_letter(char)).endswith(TETRAGRAM)
    result = []
    previous_shewa = False
    letter_index = 0
    letter_count = sum(is_letter(cluster[0]) for cluster in parts)
    for cluster in parts:
        if not is_letter(cluster[0]):
            result.append(cluster)
            continue
        shewa = SHEVA in cluster
        dot = DAGESH in cluster
        vocal = not tetra and (
            letter_index == 0
            or (letter_index < letter_count - 1 and (dot or previous_shewa))
        )
        hazaq = (
            letter_index > 0 and not previous_shewa
            if cluster[0] in BGDKPT
            else cluster[0] not in HE_ALEF and cluster[0] != VAV
        )
        marked = cluster.replace(SHEVA, SHEVA_NA) if vocal else cluster
        if dot and hazaq:
            marked = marked.replace(DAGESH, DAGESH_XAZAQ)
        result.append(marked)
        previous_shewa = shewa
        letter_index += 1
    return "".join(result)


def exception_reasons(marked):
    """Why an atom's supplied distinctions differ from the rules, counted once each."""
    predicted = clusters(apply_rules(fold(marked)))
    reasons = set()
    for actual, expected in zip(clusters(marked), predicted, strict=True):
        if not is_letter(actual[0]):
            continue
        if (SHEVA_NA in actual) != (SHEVA_NA in expected):
            reasons.add(
                "vocal shewa the rules miss"
                if SHEVA_NA in actual
                else "resting exception"
            )
        if (DAGESH_XAZAQ in actual) != (DAGESH_XAZAQ in expected):
            if actual[0] in BGDKPT:
                reasons.add("begadkefat exception")
            elif actual[0] == VAV:
                reasons.add("dagesh hazaq in vav")
            elif actual[0] in HE_ALEF:
                reasons.add("dagesh hazaq in he or alef")
            else:
                raise SDSError(
                    "unreadable generic dot outside begadkefat, vav, he or alef"
                )
    return reasons


def _validate_elements(elements, *, allow_marked):
    _require(isinstance(elements, list) and bool(elements), "empty projected verse")
    for element in elements:
        _require(isinstance(element, dict), "unknown projected element")
        kind = element.get("kind")
        if kind == "text":
            _keys(element, ("kind", "text"), "projected text")
            texts = (element["text"],)
        elif kind == "qamats":
            _keys(element, ("kind", "first", "second"), "projected qamats")
            texts = (element["first"], element["second"])
        elif kind == "layout":
            _keys(element, ("kind", "label"), "projected layout")
            _require(element["label"] in LAYOUT_MARKERS, "unknown layout")
            continue
        else:
            raise SDSError("unknown projected element kind")
        for text in texts:
            _require(isinstance(text, str) and bool(text), "missing projected text")
            _require(
                allow_marked or text == fold(text), "expected generic projected text"
            )
            _check_text(text)


def _check_text(text):
    for char in text:
        if not (is_letter(char) or char in _KEEP or char in _DROP):
            raise _unknown_character(char)


def _unknown_character(char):
    name = unicodedata.name(char, "UNNAMED CHARACTER")
    return SDSError(f"unclassified sidecar character {name} (U+{ord(char):04X})")


@dataclass(frozen=True)
class Atom:
    """One letter-bearing piece and its exact place in a projected text element."""

    element: int
    parameter: str
    piece: int
    text: str


def projected_readings(verse, edition_reading, *, allow_marked=False):
    """The full edition and Sephardic readings, retaining each atom's origin."""
    _keys(verse, ("chapter", "number", "elements"), "projected verse")
    _require(
        _positive(verse["chapter"]) and _positive(verse["number"]), "invalid verse"
    )
    _require(edition_reading in READINGS[:2], "unknown primary reading")
    _validate_elements(verse["elements"], allow_marked=allow_marked)
    readings = {}
    has_qamats = any(element["kind"] == "qamats" for element in verse["elements"])
    for reading in (
        (edition_reading, "qamats-sam") if has_qamats else (edition_reading,)
    ):
        atoms = []
        for index, element in enumerate(verse["elements"]):
            if element["kind"] == "layout":
                continue
            parameter = (
                "text"
                if element["kind"] == "text"
                else ("second" if reading == "qamats-sam" else "first")
            )
            for piece, text in enumerate(_SPLIT.split(element[parameter])):
                if any(is_letter(char) for char in text):
                    atoms.append(Atom(index, parameter, piece, text))
        readings[reading] = atoms
    return readings


def _marked_atom(generic, marked_form):
    """Transfer only the two distinctions, preserving the full projected text."""
    source = clusters(marked_form)
    target = clusters(generic)
    marked = []
    letter = 0
    for cluster in target:
        if is_letter(cluster[0]):
            selected = source[letter]
            if SHEVA_NA in selected:
                cluster = cluster.replace(SHEVA, SHEVA_NA)
            if DAGESH_XAZAQ in selected:
                cluster = cluster.replace(DAGESH, DAGESH_XAZAQ)
            letter += 1
        marked.append(cluster)
    return "".join(marked)


def match_verse(verse, entries, *, edition_reading, book=None):
    """Match prevalidated entries and return the readings and any mismatches."""
    readings = projected_readings(verse, edition_reading)
    failures = []
    for entry in entries:
        _require(
            (entry["chapter"], entry["verse"]) == (verse["chapter"], verse["number"]),
            "sidecar entry belongs to a different verse",
        )
        atoms = readings.get(entry["reading"], ())
        index = entry["atom"] - 1
        atom = atoms[index] if index < len(atoms) else None
        actual = reduce_form(fold(atom.text)) if atom else None
        expected = fold(entry["form"])
        reason = None
        if entry["reading"] not in readings:
            reason = "reading absent in MAM"
        elif atom is None:
            reason = "atom position absent in reading"
        elif entry["reading"] == "qamats-sam" and atom.parameter != "second":
            reason = "atom outside a Sephardic qamats parameter"
        if reason or actual != expected:
            matches = [
                i + 1
                for i, candidate in enumerate(atoms)
                if reduce_form(fold(candidate.text)) == expected
                and (
                    entry["reading"] != "qamats-sam" or candidate.parameter == "second"
                )
            ]
            suggestion = matches[0] if len(matches) == 1 else None
            failures.append(mismatch(book, entry, actual, reason, suggestion))
    return readings, failures


def entry_place(book, entry):
    position = (
        f"{entry['chapter']}:{entry['verse']} {entry['reading']} atom {entry['atom']}"
    )
    return position if book is None else f"{book} {position}"


def mismatch(book, entry, actual, reason=None, suggestion=None):
    current = "<missing>" if actual is None else f"«{actual}»"
    detail = f"; {reason}" if reason else ""
    possible = f"; possible position {suggestion}" if suggestion is not None else ""
    return f"{entry_place(book, entry)}: entry «{entry['form']}»; MAM {current}{detail}{possible}"


def apply_to_readings(verse, readings, entries):
    """Apply the rules and entries that passed match_verse."""
    selected = {(entry["reading"], entry["atom"]): entry["form"] for entry in entries}
    output = {**verse, "elements": [dict(element) for element in verse["elements"]]}
    texts = {}
    for reading, atoms in readings.items():
        for position, atom in enumerate(atoms, 1):
            if reading == "qamats-sam" and atom.parameter != "second":
                continue
            key = (atom.element, atom.parameter)
            if key not in texts:
                texts[key] = _SPLIT.split(
                    verse["elements"][atom.element][atom.parameter]
                )
            pieces = texts[key]
            generic = fold(atom.text)
            form = selected.get((reading, position))
            pieces[atom.piece] = (
                _marked_atom(generic, form)
                if form is not None
                else apply_rules(generic)
            )
    for (element, parameter), pieces in texts.items():
        output["elements"][element][parameter] = "".join(pieces)
    return output


def apply_sds(verse, entries, *, edition_reading):
    """Return a marked copy of a generic projected verse and both qamats parameters.

    Pass the complete sidecar entries for this verse. Use edition_reading to
    identify the first parameter and shared text as edition or cant-combined.
    """
    try:
        entries = tuple(entries)
    except TypeError as error:
        raise SDSError("sidecar entries must be iterable") from error
    positions = set()
    for entry in entries:
        validate_entry(entry)
        position = (entry["chapter"], entry["verse"], entry["reading"], entry["atom"])
        _require(position not in positions, "duplicate sidecar key")
        positions.add(position)
    readings, failures = match_verse(verse, entries, edition_reading=edition_reading)
    _require(not failures, "sidecar mismatch:\n" + "\n".join(failures))
    return apply_to_readings(verse, readings, entries)
