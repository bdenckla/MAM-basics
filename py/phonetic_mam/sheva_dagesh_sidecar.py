"""Read, check and apply the maintained shewa/dagesh sidecar to projected MAM.

Only letters and the declared vocalization dependencies survive in an entry.
Projection elements have three closed kinds: text, layout and paired qamats.
"""

from collections import Counter, defaultdict
from dataclasses import dataclass
import json
import re
import unicodedata

from mb_cmn import bib_locales, hebrew_punctuation as hpu, paths, uni_denorm
from phonetic_mam import display_schema, mam_projection, sheva_dagesh_rules as rules

SCHEMA = "mam-sheva-dagesh-sidecar-v1"
MARKS_SCHEMA = "phonetic-mam-sidecar-marks-v1"
READINGS = ("edition", "cant-combined", "qamats-sam")
_SPLIT = re.compile(f"([ {hpu.MAQ}{hpu.NU_GMAQ}])")
_KEEP = frozenset(chr(code) for code in range(0x05B0, 0x05BE)) | frozenset(
    "\N{HEBREW POINT SHIN DOT}\N{HEBREW POINT SIN DOT}"
    "\N{HEBREW POINT QAMATS QATAN}\N{HEBREW POINT JUDEO-SPANISH VARIKA}"
    + rules.SHEVA_NA
    + rules.DAGESH_XAZAQ
)
_DROP = frozenset(chr(code) for code in range(0x0591, 0x05B0)) | frozenset(
    "\N{HEBREW POINT RAFE}\N{HEBREW PUNCTUATION MAQAF}"
    "\N{HEBREW PUNCTUATION PASEQ}\N{HEBREW PUNCTUATION SOF PASUQ}"
    "\N{HEBREW PUNCTUATION NUN HAFUKHA}\N{HEBREW MARK UPPER DOT}"
    "\N{HEBREW MARK LOWER DOT}\N{COMBINING GRAPHEME JOINER} " + hpu.NU_GMAQ
)
_require = display_schema.require


def reduce_form(text):
    """Keep exactly the approved dependencies; reject an unclassified code point."""
    result = []
    for char in text:
        if rules.is_letter(char) or char in _KEEP:
            result.append(char)
        elif char not in _DROP:
            name = unicodedata.name(char, "UNNAMED CHARACTER")
            raise display_schema.PublicReleaseError(
                f"unclassified sidecar character {name} (U+{ord(char):04X})"
            )
    return uni_denorm.give_std_mark_order("".join(result))


def _keys(value, names, where):
    _require(
        isinstance(value, dict) and set(value) == set(names),
        f"{where}: unknown or missing fields",
    )


def _positive(value):
    return type(value) is int and value > 0


def _combined(book, chapter, verse):
    return bib_locales.has_dualcant(bib_locales.mk_bcvtmam(book, chapter, verse))


def _entry_key(entry):
    return (
        entry["chapter"],
        entry["verse"],
        READINGS.index(entry["reading"]),
        entry["atom"],
    )


def validate_book(book):
    """Require the closed schema, canonical order, unique keys and complete forms."""
    _keys(book, ("schema", "book", "entries"), "sidecar book")
    _require(book["schema"] == SCHEMA, "unknown sidecar schema")
    _require(book["book"] in bib_locales.ALL_BK39_IDS, "unknown sidecar book")
    _require(isinstance(book["entries"], list), "sidecar entries must be an array")
    previous = None
    for entry in book["entries"]:
        _keys(entry, ("chapter", "verse", "reading", "atom", "form"), "sidecar entry")
        _require(
            all(_positive(entry[key]) for key in ("chapter", "verse", "atom")),
            "invalid sidecar position",
        )
        _require(entry["reading"] in READINGS, "unknown sidecar reading")
        where = _entry_place(book["book"], entry)
        key = _entry_key(entry)
        _require(
            previous is None or previous < key,
            f"{where}: unsorted or duplicate sidecar key",
        )
        previous = key
        form = entry["form"]
        _require(isinstance(form, str) and bool(form), f"{where}: missing sidecar form")
        _require(
            rules.is_letter(form[0]) and reduce_form(form) == form,
            f"{where}: sidecar form {form!r} is outside the dependency set or MAM-normal order",
        )
        _require(
            all(
                sum(char in (rules.SHEVA, rules.SHEVA_NA) for char in cluster) <= 1
                and sum(char in (rules.DAGESH, rules.DAGESH_XAZAQ) for char in cluster)
                <= 1
                for cluster in rules.clusters(form)
            ),
            f"{where}: duplicate shewa or dot in sidecar form {form!r}",
        )
        _require(
            bool(rules.exception_reasons(form)),
            f"{where}: redundant sidecar entry {form!r}",
        )
    return book


def canonical_bytes(book):
    """UTF-8 and LF, with one complete entry per line and a final newline."""
    validate_book(book)
    dump = lambda value: json.dumps(value, ensure_ascii=False)
    entries = book["entries"]
    lines = [
        "{",
        f'  "schema": {dump(SCHEMA)},',
        f'  "book": {dump(book["book"])},',
        '  "entries": [',
    ]
    for index, entry in enumerate(entries):
        ordered = {
            key: entry[key] for key in ("chapter", "verse", "reading", "atom", "form")
        }
        lines.append("    " + dump(ordered) + ("," if index + 1 < len(entries) else ""))
    return ("\n".join([*lines, "  ]", "}"]) + "\n").encode("utf-8")


def data_path(book):
    _require(book in bib_locales.ALL_BK39_IDS, "unknown sidecar book")
    return (
        paths.repo_root()
        / "in/sheva-dagesh-sidecar"
        / (bib_locales.ordered_short_dash_full_39(book) + ".json")
    )


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        _require(key not in result, f"duplicate sidecar JSON field: {key}")
        result[key] = value
    return result


def read_book(book_id):
    """Read one maintained book; missing input or noncanonical bytes fail."""
    path = data_path(book_id)
    payload = path.read_bytes()
    book = json.loads(payload.decode("utf-8"), object_pairs_hook=_unique_object)
    _require(
        payload == canonical_bytes(book), f"noncanonical sidecar JSON: {path.name}"
    )
    _require(book["book"] == book_id, "sidecar filename/book identity differs")
    return book


def _require_complete_book_set():
    directory = data_path(bib_locales.ALL_BK39_IDS[0]).parent
    _require(
        {path.name for path in directory.iterdir()}
        == {"README.md", *(data_path(book).name for book in bib_locales.ALL_BK39_IDS)},
        "sidecar book set is incomplete or extended",
    )


def _validate_elements(elements):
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
            _require(
                element["label"] in display_schema.LAYOUT_MARKERS, "unknown layout"
            )
            continue
        else:
            raise display_schema.PublicReleaseError("unknown projected element kind")
        for text in texts:
            _require(isinstance(text, str) and bool(text), "missing projected text")
            reduce_form(text)


@dataclass(frozen=True)
class Atom:
    """One letter-bearing piece and its exact place in a projected text element."""

    element: int
    parameter: str
    piece: int
    text: str


def projected_readings(book, verse):
    """The full edition and Sephardic readings, retaining each atom's origin."""
    _keys(verse, ("chapter", "number", "elements"), "projected verse")
    _require(
        _positive(verse["chapter"]) and _positive(verse["number"]), "invalid verse"
    )
    _validate_elements(verse["elements"])
    edition = (
        "cant-combined"
        if _combined(book, verse["chapter"], verse["number"])
        else "edition"
    )
    readings = {}
    has_qamats = any(element["kind"] == "qamats" for element in verse["elements"])
    for reading in (edition, "qamats-sam") if has_qamats else (edition,):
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
                if any(rules.is_letter(char) for char in text):
                    atoms.append(Atom(index, parameter, piece, text))
        readings[reading] = atoms
    return readings


def _marked_atom(generic, marked_form):
    """Transfer only the two distinctions, preserving the full projected text."""
    source = rules.clusters(marked_form)
    target = rules.clusters(generic)
    marked = []
    letter = 0
    for cluster in target:
        if rules.is_letter(cluster[0]):
            selected = source[letter]
            if rules.SHEVA_NA in selected:
                cluster = cluster.replace(rules.SHEVA, rules.SHEVA_NA)
            if rules.DAGESH_XAZAQ in selected:
                cluster = cluster.replace(rules.DAGESH, rules.DAGESH_XAZAQ)
            letter += 1
        marked.append(cluster)
    return "".join(marked)


def _match_verse(book, verse, entries):
    """Return projected readings and every entry mismatch in this verse."""
    readings = projected_readings(book, verse)
    failures = []
    for entry in entries:
        _require(
            (entry["chapter"], entry["verse"]) == (verse["chapter"], verse["number"]),
            "sidecar entry belongs to a different verse",
        )
        atoms = readings.get(entry["reading"], ())
        index = entry["atom"] - 1
        atom = atoms[index] if index < len(atoms) else None
        actual = reduce_form(rules.fold(atom.text)) if atom else None
        expected = rules.fold(entry["form"])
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
                if reduce_form(rules.fold(candidate.text)) == expected
                and (
                    entry["reading"] != "qamats-sam" or candidate.parameter == "second"
                )
            ]
            suggestion = matches[0] if len(matches) == 1 else None
            failures.append(_mismatch(book, entry, actual, reason, suggestion))
    return readings, failures


def _entry_place(book, entry):
    return f"{book} {entry['chapter']}:{entry['verse']} {entry['reading']} atom {entry['atom']}"


def _mismatch(book, entry, actual, reason=None, suggestion=None):
    current = "<missing>" if actual is None else f"«{actual}»"
    detail = f"; {reason}" if reason else ""
    possible = f"; possible position {suggestion}" if suggestion is not None else ""
    return f"{_entry_place(book, entry)}: entry «{entry['form']}»; MAM {current}{detail}{possible}"


def _require_no_mismatches(failures):
    _require(not failures, "sidecar mismatch:\n" + "\n".join(failures))


def _apply_to_readings(verse, readings, entries):
    """Apply complete entries or the rules to each atom of a projected verse."""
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
            generic = rules.fold(atom.text)
            form = selected.get((reading, position))
            pieces[atom.piece] = (
                _marked_atom(generic, form)
                if form is not None
                else rules.apply_rules(generic)
            )
    for (element, parameter), pieces in texts.items():
        output["elements"][element][parameter] = "".join(pieces)
    return output


def validate_complete_sidecar(*, apply_marks=False):
    """Check all sidecar entries against MAM, optionally retaining marked verses."""
    _require_complete_book_set()
    failures, marked_books = [], []
    for book, rows in mam_projection.iter_books():
        by_verse = defaultdict(list)
        for entry in read_book(book)["entries"]:
            by_verse[entry["chapter"], entry["verse"]].append(entry)
        marked = []
        for bcvt, row in rows.items():
            verse, annotations = mam_projection.project_verse(bcvt, row)
            entries = by_verse.pop((verse["chapter"], verse["number"]), ())
            readings, mismatches = _match_verse(book, verse, entries)
            failures.extend(mismatches)
            if apply_marks and not failures:
                marked.append(
                    (bcvt, _apply_to_readings(verse, readings, entries), annotations)
                )
        for entries in by_verse.values():
            failures.extend(
                _mismatch(book, entry, None, "verse absent in MAM") for entry in entries
            )
        if apply_marks and not failures:
            dual_source = (
                [row.EP for row in rows.values()]
                if book in bib_locales.BK39IDS_OF_BOOKS_WITH_DUALCANT
                else []
            )
            marked_books.append((book, marked, dual_source))
    _require_no_mismatches(failures)
    return marked_books


def from_marks_book(book):
    """Reduce a fully reconciled marks stream to the exceptions the rules need."""
    _keys(book, ("schema", "book", "verses"), "marks book")
    _require(book["schema"] == MARKS_SCHEMA, "unknown marks schema")
    _require(book["book"] in bib_locales.ALL_BK39_IDS, "unknown marks book")
    _require(
        isinstance(book["verses"], list) and bool(book["verses"]), "empty marks book"
    )
    entries, counts, following_qatan = [], {}, []
    previous = None
    for verse in book["verses"]:
        _keys(verse, ("chapter", "number", "elements"), "marks verse")
        key = (verse["chapter"], verse["number"])
        _require(
            previous is None or previous < key, "unsorted or duplicate marks verse"
        )
        previous = key
        for reading, atoms in projected_readings(book["book"], verse).items():
            counter = counts.setdefault(reading, Counter())
            for position, atom in enumerate(atoms, 1):
                if reading == "qamats-sam" and atom.parameter != "second":
                    continue
                counter["atoms"] += 1
                reasons = rules.exception_reasons(atom.text)
                if not reasons:
                    continue
                entry = {
                    "chapter": verse["chapter"],
                    "verse": verse["number"],
                    "reading": reading,
                    "atom": position,
                    "form": reduce_form(atom.text),
                }
                entries.append(entry)
                counter["entries"] += 1
                counter.update(reasons)
                clusters = rules.clusters(entry["form"])
                if any(
                    rules.SHEVA_NA in cluster
                    and "\N{HEBREW POINT QAMATS QATAN}" in previous_cluster
                    for previous_cluster, cluster in zip(clusters, clusters[1:])
                ):
                    following_qatan.append(entry)
    sidecar = {"schema": SCHEMA, "book": book["book"], "entries": entries}
    validate_book(sidecar)
    return sidecar, counts, following_qatan


def import_sidecar(*, replace_existing=False):
    """Bootstrap from current marks; protect later maintained changes by default."""
    # This hand-run path reads the private source every time. Ordinary sidecar
    # validation and application have no private-input import or fallback.
    from phonetic_mam import private_source
    from phonetic_mam.exporter import replace_bytes

    payloads, counts, following_qatan = {}, {}, []
    for source in private_source.iter_adapter_books("marks"):
        book, book_counts, qatan = from_marks_book(source)
        payloads[data_path(book["book"])] = canonical_bytes(book)
        for reading, counter in book_counts.items():
            counts.setdefault(reading, Counter()).update(counter)
        following_qatan.extend({"book": book["book"], **entry} for entry in qatan)
    _require(
        len(payloads) == len(bib_locales.ALL_BK39_IDS), "incomplete sidecar import"
    )
    directory = next(iter(payloads)).parent
    if directory.exists():
        _require(
            {path.name for path in directory.iterdir()}
            <= {"README.md", *(path.name for path in payloads)},
            "unexpected existing sidecar artifact",
        )
    maintained = any(path.exists() for path in payloads)
    differing = [
        path.name
        for path, payload in payloads.items()
        if (path.exists() and path.read_bytes() != payload)
        or (maintained and not path.exists())
    ]
    _require(
        replace_existing or not differing,
        "maintained sidecar differs; repair entries individually or explicitly use "
        "--replace-existing: " + ", ".join(differing),
    )
    directory.mkdir(parents=True, exist_ok=True)
    for path, payload in payloads.items():
        if not path.exists() or path.read_bytes() != payload:
            replace_bytes(path, payload)
    summary = {
        "books": len(payloads),
        "readings": {
            reading: dict(counts[reading]) for reading in READINGS if reading in counts
        },
        "vocal_shewa_after_qamats_qatan": following_qatan,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return summary
