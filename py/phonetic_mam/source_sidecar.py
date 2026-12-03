"""Read the maintained source-shaped sidecar alongside raw MAM-parsed plus."""

from collections import defaultdict
import json

from mb_cmn import bib_locales, paths
from phonetic_mam import mam_projection, sds


def _entry_key(entry):
    path = tuple((isinstance(part, str), part) for part in entry["path"])
    return entry["chapter"], entry["verse"], path, entry["offset"]


def _without_position(entry):
    return {key: entry[key] for key in ("path", "offset", "form")}


def canonical_bytes(book):
    """Validate and serialize a book with one exception per line."""
    sds._keys(book, ("schema", "book", "entries"), "source sidecar book")
    sds._require(
        book["schema"] == sds.SOURCE_SIDECAR_SCHEMA, "unknown source sidecar schema"
    )
    sds._require(
        book["book"] in bib_locales.ALL_BK39_IDS, "unknown source sidecar book"
    )
    sds._require(
        isinstance(book["entries"], list), "source sidecar entries must be an array"
    )
    lines = [
        "{",
        f'  "schema": {json.dumps(book["schema"])},',
        f'  "book": {json.dumps(book["book"])},',
        '  "entries": [',
    ]
    previous = None
    for index, entry in enumerate(book["entries"]):
        sds._keys(
            entry, ("chapter", "verse", "path", "offset", "form"), "source book entry"
        )
        chapter, verse = entry["chapter"], entry["verse"]
        sds._require(
            sds._positive(chapter) and sds._positive(verse),
            "invalid source entry verse",
        )
        inner = _without_position(entry)
        sds.validate_source_entry(inner)
        key = _entry_key(entry)
        sds._require(
            previous is None or previous < key,
            f'{book["book"]} {chapter}:{verse}: unsorted or duplicate source sidecar entry',
        )
        previous = key
        line = json.dumps(
            {"chapter": chapter, "verse": verse, **inner}, ensure_ascii=False
        )
        lines.append("    " + line + ("," if index + 1 < len(book["entries"]) else ""))
    return ("\n".join([*lines, "  ]", "}"]) + "\n").encode("utf-8")


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        sds._require(key not in result, f"duplicate source sidecar JSON key {key!r}")
        result[key] = value
    return result


def source_directory():
    return paths.repo_root() / "in/sheva-dagesh-sidecar-source"


def read_book(book, directory=None):
    """Read one matching, canonical book and group its entries by verse."""
    root = source_directory() if directory is None else directory
    payload = (
        root / (bib_locales.ordered_short_dash_full_39(book) + ".json")
    ).read_bytes()
    record = json.loads(payload.decode("utf-8"), object_pairs_hook=_unique_object)
    sds._require(
        payload == canonical_bytes(record), f"{book}: noncanonical source sidecar"
    )
    sds._require(record["book"] == book, f"{book}: sidecar filename and book differ")
    by_verse = defaultdict(list)
    for entry in record["entries"]:
        by_verse[entry["chapter"], entry["verse"]].append(_without_position(entry))
    return by_verse


def iter_verses(*, books=None, mam_parsed_dir=None, sidecar_dir=None):
    """Yield raw verse envelopes with the exact sidecar bundle each requires."""
    for book, rows in mam_projection.iter_books(books, mam_parsed_dir):
        entries = read_book(book, sidecar_dir)
        sds._require(bool(rows), f"{book}: empty source verse inventory")
        for bcvt, row in rows.items():
            _, chapter, verse = bib_locales.bcvt_get_bcv_triple(bcvt)
            identity = {"book": book, "chapter": chapter, "verse": verse}
            yield (
                {**identity, "row": [list(row.CP), list(row.DP), list(row.EP)]},
                {
                    "schema": sds.SOURCE_SIDECAR_SCHEMA,
                    **identity,
                    "entries": entries.pop((chapter, verse), []),
                },
            )
        sds._require(
            not entries,
            f"{book}: source sidecar names an absent verse {tuple(entries)}",
        )


def validate_complete_sidecar():
    """Check the maintained book set and match every entry to source Scripture."""
    expected = {
        bib_locales.ordered_short_dash_full_39(book) + ".json"
        for book in bib_locales.ALL_BK39_IDS
    }
    actual = {path.name for path in source_directory().glob("*.json")}
    sds._require(
        actual == expected, "source sidecar book set is incomplete or extended"
    )
    for verse, bundle in iter_verses():
        sds.apply_sds(verse, bundle)
