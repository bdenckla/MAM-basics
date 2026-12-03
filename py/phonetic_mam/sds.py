"""Supply shewa and dagesh distinctions in a MAM-parsed-plus verse.

Copy this module by itself. See doc/phonetic-mam-sds.md for the interface.
SPDX-License-Identifier: GPL-3.0-only
"""

from collections import defaultdict
from copy import deepcopy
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
    """A verse or sidecar entry is incompatible with SDS."""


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
    _validate_marked_form(entry["form"], where)


def _validate_marked_form(form, where):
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


def apply_projected_sds(verse, entries, *, edition_reading):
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


SOURCE_SIDECAR_SCHEMA = "mam-sheva-dagesh-sidecar-v2"
_SOURCE_BOOKS = frozenset(
    (
        "Genesis",
        "Exodus",
        "Levit",
        "Numbers",
        "Deuter",
        "Joshua",
        "Judges",
        "1Samuel",
        "2Samuel",
        "1Kings",
        "2Kings",
        "Isaiah",
        "Jeremiah",
        "Ezekiel",
        "Hosea",
        "Joel",
        "Amos",
        "Obadiah",
        "Jonah",
        "Micah",
        "Nahum",
        "Habakkuk",
        "Tsefaniah",
        "Haggai",
        "Zechariah",
        "Malachi",
        "Psalms",
        "Proverbs",
        "Job",
        "Song of Songs",
        "Ruth",
        "Lamentations",
        "Ecclesiastes",
        "Esther",
        "Daniel",
        "Ezra",
        "Nehemiah",
        "1Chronicles",
        "2Chronicles",
    )
)
_SILLUQ = "מ:סילוק לפני געיה"
_QERE_ONLY = "קרי ולא כתיב"
_KETIV_ONLY = "כתיב ולא קרי"
_SPECIAL_LETTER = "מ:אות-מיוחדת-במילה"
_LEGARMEH = "מ:לגרמיה-2"
_PASEQ = "מ:פסק"
_LETTER_TEMPLATES = ("מ:אות-ג", "מ:אות-ק", "מ:אות תלויה")
_PARASHAH_LAYOUT = (
    "מ:אין פרשה בתחילת פרק",
    "מ:אין פרשה בתחילת פרק בספרי אמ״ת",
    "מ:אין רווח של פרשה בתחילת פרשת השבוע",
)
_LAYOUT_WITH_OPTION = ("סס", "ססס", "פפ", "פפפ")
_SOURCE_BOUNDARIES = frozenset(
    (
        *_PARASHAH_LAYOUT,
        *_LAYOUT_WITH_OPTION,
        "מ:ששש",
        "ר0",
        "ר1",
        "ר2",
        "ר3",
        "ר4",
        _PASEQ,
        "מ:מקף אפור",
        _KETIV_ONLY,
    )
)
_SOURCE_COPIES = (
    "מ:נו״ן הפוכה",
    "מ:פסוק",
    "מ:עלייה",
    "מ:ספר חדש",
    "מ:רווח בתרי עשר בפסוק הראשון",
    "מ:רווח לספר בתהלים בפסוק הראשון",
    "מ:קישור בהערה",
    "מ:קישור פנימי בהערה",
    "ש",
    _LEGARMEH,
)
_SOURCE_TEXT_FIELDS = {
    **dict.fromkeys(_LETTER_TEMPLATES, ("1",)),
    "מודגש": ("1",),
    "מ:סיום בטוב": ("1",),
    "נוסח": ("1",),
    "מ:הערה-2": ("1",),
    _SILLUQ: ("1",),
    "כו״ק": ("2",),
    "קו״כ": ("2",),
    "מ:כו״ק מיוחד": ("2",),
    "מ:קו״כ-אם-2": ("1", "3"),
    "מ:דחי": ("1", "2"),
    "מ:צינור": ("1", "2"),
    "מ:קמץ": ("ד", "ס"),
    "מ:כפול": ("א", "ב"),
}

# This table is checked against the repository's current-plus schema. It lives
# here so the copyable decoder has no imports from MAM-basics.
_SOURCE_REQUIRED_PARAMS = {
    **dict.fromkeys(
        (
            *_PARASHAH_LAYOUT,
            *_LAYOUT_WITH_OPTION,
            "מ:ששש",
            "ר0",
            "ר1",
            "ר2",
            "ר3",
            "ר4",
            _PASEQ,
            "מ:מקף אפור",
            "ש",
            _LEGARMEH,
        ),
        (),
    ),
    **dict.fromkeys(
        (
            *_LETTER_TEMPLATES,
            "מ:סיום בטוב",
            "מודגש",
            "מ:נו״ן הפוכה",
            "מ:ספר חדש",
            "מ:רווח בתרי עשר בפסוק הראשון",
            "מ:רווח לספר בתהלים בפסוק הראשון",
        ),
        ("1",),
    ),
    **dict.fromkeys(
        (
            "כו״ק",
            "קו״כ",
            _KETIV_ONLY,
            _QERE_ONLY,
            _SILLUQ,
            "מ:דחי",
            "מ:צינור",
            "נוסח",
            "מ:קישור בהערה",
            "מ:קישור פנימי בהערה",
        ),
        ("1", "2"),
    ),
    "מ:כו״ק מיוחד": ("1", "2", "סוג"),
    "מ:קו״כ-אם-2": ("1", "2", "3"),
    "מ:הערה-2": ("1", "2", "3"),
    "מ:פסוק": ("1", "2", "3"),
    _SPECIAL_LETTER: ("1", "2", "3", "4", "5"),
    "מ:עלייה": ("א", "ב0"),
    "מ:כפול": ("כפול", "א", "ב"),
    "מ:קמץ": ("ד", "ס"),
}
_SOURCE_OPTIONAL_PARAMS = {
    **dict.fromkeys(_LAYOUT_WITH_OPTION, ("1",)),
    _KETIV_ONLY: ("3",),
    "מ:קו״כ-אם-2": ("מקורות", "סוג"),
    "מ:פסוק": ("סדר", "עלייה"),
    "מ:עלייה": ("ב1", "ב2", "ב3", "ג0", "ג1", "ג2", "ג3"),
}
_METEG_POINT = "\N{HEBREW POINT METEG}"
_SLH_PUNCTUATION = {
    _LEGARMEH: "\N{HEBREW PUNCTUATION PASEQ}",
    _PASEQ: "\N{DOUBLE VERTICAL LINE}",
}
_NUN_HAFUKHA = "\N{HEBREW PUNCTUATION NUN HAFUKHA}"
_SOURCE_POINTS = frozenset((SHEVA, DAGESH))


def _source_identity(record):
    book, chapter, verse = (record[key] for key in ("book", "chapter", "verse"))
    _require(isinstance(book, str) and book in _SOURCE_BOOKS, "unknown SDS book")
    _require(_positive(chapter) and _positive(verse), "invalid SDS verse identity")
    return book, chapter, verse


def validate_source_entry(entry):
    """Return the string address of a validated source-shaped exception."""
    _keys(entry, ("path", "offset", "form"), "source sidecar entry")
    path, offset = entry["path"], entry["offset"]
    _require(
        isinstance(path, list)
        and len(path) >= 2
        and type(path[0]) is int
        and path[0] == 2
        and all(
            (type(part) is int and part >= 0) or isinstance(part, str)
            for part in path[1:]
        )
        and type(offset) is int
        and offset >= 0,
        "invalid source sidecar address",
    )
    _validate_marked_form(entry["form"], f"source sidecar {path!r} offset {offset}")
    return tuple(path), offset


def _source_template(node, path):
    _require(
        isinstance(node, dict)
        and isinstance(node.get("tmpl_name"), str)
        and set(node) <= {"tmpl_name", "tmpl_params"},
        f"invalid source template at {path!r}",
    )
    name = node["tmpl_name"].replace('"', "\N{HEBREW PUNCTUATION GERSHAYIM}")
    required = _SOURCE_REQUIRED_PARAMS.get(name)
    _require(required is not None, f"unknown source template {name!r} at {path!r}")
    params = node.get("tmpl_params", {})
    _require(isinstance(params, dict), f"invalid parameter mapping at {path!r}")
    allowed = {*required, *_SOURCE_OPTIONAL_PARAMS.get(name, ())}
    _require(
        set(required) <= params.keys() <= allowed,
        f"invalid parameters for {name!r} at {path!r}",
    )
    return name, params


def _singleton_source_text(node, path):
    if isinstance(node, list) and len(node) == 1:
        node, path = node[0], (*path, 0)
    _require(isinstance(node, str), f"expected a single string at {path!r}")
    return node, path


def _validate_silluq_source(params, path):
    text, _ = _singleton_source_text(params["1"], (*path, "1"))
    position, _ = _singleton_source_text(params["2"], (*path, "2"))
    letters = "".join(char for char in text if is_letter(char))
    _require(
        bool(letters)
        and is_letter(text[:1])
        and position.count(_METEG_POINT) == 1
        and position.replace(_METEG_POINT, "") == letters
        and position.index(_METEG_POINT) > 0
        and all(
            is_letter(char)
            or (
                (0x0591 <= ord(char) <= 0x05C9 or ord(char) == 0xFB1E)
                and (
                    unicodedata.category(char) == "Mn"
                    or char in (SHEVA_NA, DAGESH_XAZAQ)
                )
            )
            for char in text
        ),
        f"invalid silluq position at {path!r}",
    )
    letter_marks = [cluster.count(_METEG_POINT) for cluster in clusters(text)]
    silluq_index = position.index(_METEG_POINT) - 1
    _require(
        max(letter_marks) == 1
        and letter_marks[silluq_index] == 1
        and any(letter_marks[silluq_index + 1 :]),
        f"silluq scaffold disagrees with text at {path!r}",
    )


def _validate_source_tree(node, path):
    if isinstance(node, str):
        return
    if isinstance(node, list):
        for index, child in enumerate(node):
            _validate_source_tree(child, (*path, index))
        return
    name, params = _source_template(node, path)
    param_path = (*path, "tmpl_params")
    if name == _SILLUQ:
        _validate_silluq_source(params, param_path)
    elif name == _QERE_ONLY:
        _qere_copies(params, param_path)
    elif name == _SPECIAL_LETTER:
        _special_letter_copies(params, param_path)
    # All parameters have a closed shape, including copied apparatus. The
    # Scripture traversal separately selects fields by their roles.
    for key, child in params.items():
        _validate_source_tree(child, (*param_path, key))


def _qere_copies(params, path):
    bracketed, bracketed_path = _singleton_source_text(params["1"], (*path, "1"))
    plain, plain_path = _singleton_source_text(params["2"], (*path, "2"))
    _require(bracketed == f"[{plain}]", f"bracketed qere differs at {path!r}")
    return plain, plain_path, bracketed_path


def _special_letter_copies(params, path):
    target, target_path = params["1"], (*path, "1")
    continuous, continuous_path = _singleton_source_text(params["2"], (*path, "2"))
    pieces = (
        [(child, (*target_path, index)) for index, child in enumerate(target)]
        if isinstance(target, list)
        else [(target, target_path)]
    )
    flattened = []
    for child, child_path in pieces:
        if isinstance(child, str):
            flattened.append((child, child_path))
            continue
        name, child_params = _source_template(child, child_path)
        if name in _LETTER_TEMPLATES:
            flattened.append(
                _singleton_source_text(
                    child_params["1"], (*child_path, "tmpl_params", "1")
                )
            )
        else:
            _require(
                name in _SLH_PUNCTUATION,
                f"unknown special-letter content at {child_path!r}",
            )
            flattened.append((_SLH_PUNCTUATION[name], None))
    _require(
        "".join(piece for piece, _ in flattened) == continuous,
        f"special-letter copies differ at {path!r}",
    )
    return flattened, continuous_path


@dataclass(frozen=True, slots=True)
class _Fragment:
    text: str
    path: tuple
    offset: int = 0


def _source_events(node, path, aliases):
    if isinstance(node, str):
        if node == _NUN_HAFUKHA + "__":
            yield None
        elif node != "__":
            yield from _fragment_events(node, path)
        return
    if isinstance(node, list):
        for index, child in enumerate(node):
            yield from _source_events(child, (*path, index), aliases)
        return
    name, params = _source_template(node, path)
    param_path = (*path, "tmpl_params")
    if name == _QERE_ONLY:
        plain, plain_path, bracketed_path = _qere_copies(params, param_path)
        _add_aliases(aliases, plain, plain_path, bracketed_path, 1)
        yield from _fragment_events(plain, plain_path)
    elif name == _SPECIAL_LETTER:
        pieces, continuous_path = _special_letter_copies(params, param_path)
        offset = 0
        for piece, piece_path in pieces:
            if piece_path is not None:
                _add_aliases(aliases, piece, piece_path, continuous_path, offset)
            offset += len(piece)
        yield from _source_events(params["1"], (*param_path, "1"), aliases)
    elif name in _SOURCE_TEXT_FIELDS:
        fields = _SOURCE_TEXT_FIELDS[name]
        if len(fields) == 1:
            (key,) = fields
            yield from _source_events(params[key], (*param_path, key), aliases)
        else:
            yield tuple(
                tuple(_source_events(params[key], (*param_path, key), aliases))
                for key in fields
            )
    elif name in _SOURCE_BOUNDARIES:
        yield None
    elif name not in _SOURCE_COPIES:
        raise SDSError(f"unclassified source template {name!r} at {path!r}")


def _add_aliases(aliases, text, path, duplicate, start):
    for offset, char in enumerate(text):
        if char in _SOURCE_POINTS:
            aliases[path, offset].append((duplicate, start + offset))


def _fragment_events(text, path):
    _require(text == fold(text), f"expected generic Scripture at {path!r}")
    _check_text(text)
    offset = 0
    for index, part in enumerate(_SPLIT.split(text)):
        if index % 2:
            yield None
        elif part:
            yield _Fragment(part, path, offset)
        offset += len(part)


def _source_atom_fragments(events, pending, atoms):
    """Share closed atoms and keep only the open atom across a branch join."""
    for event in events:
        if event is None:
            atoms.update(pending - {()})
            pending = {()}
        elif isinstance(event, _Fragment):
            pending = {(*candidate, event) for candidate in pending}
        else:
            pending = {
                suffix
                for branch in event
                for suffix in _source_atom_fragments(branch, pending, atoms)
            }
    return pending


def _source_atoms(row):
    aliases = defaultdict(list)
    completed = set()
    pending = _source_atom_fragments(
        _source_events(row[2], (2,), aliases), {()}, completed
    )
    completed.update(pending - {()})
    atoms = []
    for fragments in completed:
        text = "".join(fragment.text for fragment in fragments)
        anchor = next(
            (
                (fragment.path, fragment.offset + index)
                for fragment in fragments
                for index, char in enumerate(fragment.text)
                if is_letter(char)
            ),
            None,
        )
        if anchor is not None:
            atoms.append((anchor, fragments, text))
        elif any(char in _SOURCE_POINTS for char in text):
            raise SDSError("source shewa or dot outside a Hebrew atom")
    return atoms, aliases


def _record_source_marks(votes, fragments, marked, identity):
    cursor = 0
    for fragment in fragments:
        for index, char in enumerate(fragment.text):
            if char in _SOURCE_POINTS:
                address = fragment.path, fragment.offset + index
                supplied = marked[cursor + index]
                prior = votes.setdefault(address, (supplied, fragments))
                if prior[0] != supplied:
                    paths = [
                        tuple((part.path, part.offset) for part in candidate)
                        for candidate in (prior[1], fragments)
                    ]
                    raise SDSError(
                        f"{identity!r}: competing distinctions at {address!r} "
                        f"from atom paths {paths[0]!r} and {paths[1]!r}"
                    )
        cursor += len(fragment.text)


def _source_replacements(result, votes, aliases):
    replacements = defaultdict(dict)
    for (path, offset), (char, _) in votes.items():
        if char in (SHEVA_NA, DAGESH_XAZAQ):
            replacements[path][offset] = char
            for duplicate_path, duplicate_offset in aliases.get((path, offset), ()):
                replacements[duplicate_path][duplicate_offset] = char
    for path, offsets in replacements.items():
        parent = result
        for part in path[:-1]:
            parent = parent[part]
        key = path[-1]
        text = list(parent[key])
        for offset, char in offsets.items():
            text[offset] = char
        parent[key] = "".join(text)


def apply_sds(verse, sidecar):
    """Return a marked copy of a complete MAM-parsed-plus verse and its templates."""
    _keys(verse, ("book", "chapter", "verse", "row"), "source verse")
    _keys(sidecar, ("schema", "book", "chapter", "verse", "entries"), "verse sidecar")
    identity = _source_identity(verse)
    _require(
        sidecar["schema"] == SOURCE_SIDECAR_SCHEMA, "unknown source sidecar schema"
    )
    _require(
        _source_identity(sidecar) == identity, "sidecar belongs to a different verse"
    )
    _require(
        isinstance(sidecar["entries"], list), "source sidecar entries must be an array"
    )
    entries = {}
    for entry in sidecar["entries"]:
        address = validate_source_entry(entry)
        _require(address not in entries, f"duplicate source sidecar entry {address!r}")
        entries[address] = entry["form"]
    row = verse["row"]
    _require(
        isinstance(row, list)
        and len(row) == 3
        and all(isinstance(cell, list) for cell in row),
        "source row must contain three cell arrays",
    )
    _validate_source_tree(row, ())
    atoms, aliases = _source_atoms(row)
    missing = entries.keys() - {anchor for anchor, _, _ in atoms}
    _require(
        not missing,
        f"{identity!r}: absent or ineligible source sidecar addresses {missing!r}",
    )
    votes = {}
    for anchor, fragments, text in atoms:
        expected = entries.get(anchor)
        if expected is not None:
            _require(
                reduce_form(text) == fold(expected),
                f"{identity!r}: source sidecar form mismatch at {anchor!r}",
            )
            marked = _marked_atom(text, expected)
        else:
            marked = apply_rules(text)
        _record_source_marks(votes, fragments, marked, identity)
    result = deepcopy(verse)
    _source_replacements(result["row"], votes, aliases)
    return result
