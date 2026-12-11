"""Read, check and apply the maintained shewa/dagesh sidecar to projected MAM.

Only letters and the declared vocalization dependencies survive in an entry.
Projection elements have three closed kinds: text, layout and paired qamats.
"""

from collections import Counter, defaultdict
import json

from mb_cmn import bib_locales, paths
from phonetic_mam import display_schema, mam_projection, sds

SCHEMA = "mam-sheva-dagesh-sidecar-v1"
MARKS_SCHEMA = "phonetic-mam-sidecar-marks-v1"
_require = display_schema.require


def _keys(value, names, where):
    _require(
        isinstance(value, dict) and set(value) == set(names),
        f"{where}: unknown or missing fields",
    )


def edition_reading(bcvt):
    """Identify MAM's primary projection at this verse."""
    return "cant-combined" if bib_locales.has_dualcant(bcvt) else "edition"


def _entry_key(entry):
    return (
        entry["chapter"],
        entry["verse"],
        sds.READINGS.index(entry["reading"]),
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
        sds.validate_entry(entry, book=book["book"])
        key = _entry_key(entry)
        _require(
            previous is None or previous < key,
            f"{sds.entry_place(book['book'], entry)}: unsorted or duplicate sidecar key",
        )
        previous = key
    return book


def canonical_bytes(book):
    """UTF-8 and LF, with one complete entry per line and a final newline."""
    validate_book(book)

    def dump(value):
        return json.dumps(value, ensure_ascii=False)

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


def data_path(book, directory=None):
    _require(book in bib_locales.ALL_BK39_IDS, "unknown sidecar book")
    root = (
        paths.repo_root() / "in/sheva-dagesh-sidecar"
        if directory is None
        else directory
    )
    return root / (bib_locales.ordered_short_dash_full_39(book) + ".json")


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        _require(key not in result, f"duplicate sidecar JSON field: {key}")
        result[key] = value
    return result


def read_book(book_id, directory=None):
    """Read one maintained book; missing input or noncanonical bytes fail."""
    path = data_path(book_id, directory)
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


def validate_complete_sidecar(*, apply_marks=False):
    """Check all sidecar entries against MAM, optionally retaining marked verses."""
    _require_complete_book_set()
    marked_books = []
    for book, rows, marked in iter_checked_books(apply_marks=apply_marks):
        if apply_marks:
            dual_source = (
                [row.EP for row in rows.values()]
                if book in bib_locales.BK39IDS_OF_BOOKS_WITH_DUALCANT
                else []
            )
            marked_books.append(
                (
                    book,
                    [(bcvt, result, notes) for bcvt, _, result, notes in marked],
                    dual_source,
                )
            )
    return marked_books


def iter_checked_books(
    *, apply_marks, books=None, mam_parsed_dir=None, sidecar_dir=None
):
    """Yield source rows and any marked projections from selected public inputs."""
    failures = []
    for book, rows in mam_projection.iter_books(books, mam_parsed_dir):
        _require(bool(rows), f"{book}: no projected verses")
        by_verse = defaultdict(list)
        for entry in read_book(book, sidecar_dir)["entries"]:
            by_verse[entry["chapter"], entry["verse"]].append(entry)
        marked = []
        for bcvt, row in rows.items():
            verse, annotations = mam_projection.project_verse(bcvt, row)
            entries = by_verse.pop((verse["chapter"], verse["number"]), ())
            readings, mismatches = sds.match_verse(
                verse, entries, edition_reading=edition_reading(bcvt), book=book
            )
            failures.extend(mismatches)
            if apply_marks and not failures:
                marked.append(
                    (
                        bcvt,
                        verse,
                        sds.apply_to_readings(verse, readings, entries),
                        annotations,
                    )
                )
        for entries in by_verse.values():
            failures.extend(
                sds.mismatch(book, entry, None, "verse absent in MAM")
                for entry in entries
            )
        yield book, rows, marked
    _require(not failures, "sidecar mismatch:\n" + "\n".join(failures))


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
        bcvt = bib_locales.mk_bcvtmam(book["book"], *key)
        for reading, atoms in sds.projected_readings(
            verse, edition_reading(bcvt), allow_marked=True
        ).items():
            counter = counts.setdefault(reading, Counter())
            for position, atom in enumerate(atoms, 1):
                if reading == "qamats-sam" and atom.parameter != "second":
                    continue
                counter["atoms"] += 1
                reasons = sds.exception_reasons(atom.text)
                if not reasons:
                    continue
                entry = {
                    "chapter": verse["chapter"],
                    "verse": verse["number"],
                    "reading": reading,
                    "atom": position,
                    "form": sds.reduce_form(atom.text),
                }
                entries.append(entry)
                counter["entries"] += 1
                counter.update(reasons)
                clusters = sds.clusters(entry["form"])
                if any(
                    sds.SHEVA_NA in cluster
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
            reading: dict(counts[reading])
            for reading in sds.READINGS
            if reading in counts
        },
        "vocal_shewa_after_qamats_qatan": following_qatan,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return summary
