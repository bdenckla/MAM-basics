"""Read the maintained source-shaped sidecar alongside raw MAM-parsed plus.

Each sidecar file has the name of a MAM-parsed-plus file. Its book39s list
parallels that file's: one item for each of its books, in the same order, with
the book's identifier and entries.
"""

from collections import defaultdict
import json

from mb_cmn import bib_locales, paths
from phonetic_mam import mam_projection, sds

FILE_SCHEMA = "mam-sheva-dagesh-sidecar-v3"


def _entry_key(entry):
    path = tuple((isinstance(part, str), part) for part in entry["path"])
    return entry["chapter"], entry["verse"], path, entry["offset"]


def _without_position(entry):
    return {key: entry[key] for key in ("path", "offset", "form")}


def _entry_lines(book, entries):
    """Validate one book's entries and serialize each on a line of its own."""
    sds._require(isinstance(entries, list), "source sidecar entries must be an array")
    lines = []
    previous = None
    for index, entry in enumerate(entries):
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
            f"{book} {chapter}:{verse}: unsorted or duplicate source sidecar entry",
        )
        previous = key
        line = json.dumps(
            {"chapter": chapter, "verse": verse, **inner}, ensure_ascii=False
        )
        lines.append("        " + line + ("," if index + 1 < len(entries) else ""))
    return lines


def canonical_bytes(record):
    """Validate and serialize a sidecar file with one entry per line."""
    sds._keys(record, ("schema", "book39s"), "source sidecar file")
    sds._require(record["schema"] == FILE_SCHEMA, "unknown source sidecar file schema")
    groups = record["book39s"]
    sds._require(
        isinstance(groups, list) and bool(groups),
        "source sidecar book39s must be a nonempty array",
    )
    lines = [
        "{",
        f'  "schema": {json.dumps(record["schema"])},',
        '  "book39s": [',
    ]
    for index, group in enumerate(groups):
        sds._keys(group, ("book", "entries"), "source sidecar book")
        book = group["book"]
        sds._require(book in bib_locales.ALL_BK39_IDS, "unknown source sidecar book")
        lines += ["    {", f'      "book": {json.dumps(book)},', '      "entries": [']
        lines += _entry_lines(book, group["entries"])
        lines += ["      ]", "    }" + ("," if index + 1 < len(groups) else "")]
    return ("\n".join([*lines, "  ]", "}"]) + "\n").encode("utf-8")


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        sds._require(key not in result, f"duplicate source sidecar JSON key {key!r}")
        result[key] = value
    return result


def source_directory():
    return paths.repo_root() / "Sheva-dagesh-sidecar"


def read_changed_shewas():
    """Read the public provenance records for editorial shewa changes."""
    path = source_directory() / "provenance" / "changed-shewas.json"
    data = json.loads(
        path.read_text(encoding="utf-8"), object_pairs_hook=_unique_object
    )
    sds._keys(data, ("schema", "changed_shewas"), path.name)
    sds._require(
        data["schema"] == "mam-sheva-dagesh-sidecar-changed-shewas-v1",
        f"{path.name}: unknown schema",
    )
    records = data["changed_shewas"]
    sds._require(isinstance(records, list) and records, f"{path.name}: missing records")
    return records


def file_name(bk24id):
    """Name a book24's sidecar file as MAM-parsed plus names its file."""
    return bib_locales.ordered_short_dash_full_24(bk24id) + ".json"


def read_file(bk24id, directory=None):
    """Read one matching, canonical file and group each book's entries by verse."""
    root = source_directory() if directory is None else directory
    name = file_name(bk24id)
    payload = (root / name).read_bytes()
    record = json.loads(payload.decode("utf-8"), object_pairs_hook=_unique_object)
    sds._require(
        payload == canonical_bytes(record), f"{name}: noncanonical source sidecar"
    )
    books = tuple(group["book"] for group in record["book39s"])
    expected = bib_locales.bk39ids_of_bk24(bk24id)
    sds._require(books == expected, f"{name}: sidecar books {books} are not {expected}")
    result = {}
    for group in record["book39s"]:
        by_verse = defaultdict(list)
        for entry in group["entries"]:
            by_verse[entry["chapter"], entry["verse"]].append(_without_position(entry))
        result[group["book"]] = by_verse
    return result


def iter_verses(*, books=None, mam_parsed_dir=None, sidecar_dir=None, failures=None):
    """Yield raw verse envelopes with the exact sidecar bundle each requires.

    An entry for a verse that MAM lacks raises, or, when failures is a list,
    is added to it as a failure line once its book's verses have been yielded.
    """
    files = {}
    for book, rows in mam_projection.iter_books(books, mam_parsed_dir):
        bk24id = bib_locales.bk24id(book)
        if bk24id not in files:
            files = {bk24id: read_file(bk24id, sidecar_dir)}
        entries = files[bk24id][book]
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
        if failures is None:
            sds._require(
                not entries,
                f"{book}: source sidecar names an absent verse {tuple(entries)}",
            )
        else:
            failures.extend(
                _failure(book, chapter, verse, entry, (), "verse absent in MAM")
                for (chapter, verse), absent in sorted(entries.items())
                for entry in absent
            )


def _address(path, offset):
    return f"path {json.dumps(list(path), ensure_ascii=False)} offset {offset}"


def _failure(book, chapter, verse, entry, current, reason=None, suggestion=None):
    """Name a failing entry with its verse, its address and both forms."""
    shown = " or ".join(f"«{form}»" for form in current) if current else "<missing>"
    detail = f"; {reason}" if reason else ""
    possible = f"; possible address {_address(*suggestion)}" if suggestion else ""
    return (
        f"{book} {chapter}:{verse} {_address(entry['path'], entry['offset'])}: "
        f"entry «{entry['form']}»; MAM {shown}{detail}{possible}"
    )


def _verse_failures(verse, bundle):
    """List each entry whose address starts no atom or an atom of another form.

    The reduced forms of the atoms at an entry's address are MAM's current
    forms. A possible address is offered when exactly one other address in the
    verse starts an atom with the entry's folded form.
    """
    sds._validate_source_tree(verse["row"], ())
    atoms, _ = sds._source_atoms(verse["row"])
    forms = defaultdict(set)
    for anchor, _, text in atoms:
        forms[anchor].add(sds.reduce_form(text))
    failures = []
    for entry in bundle["entries"]:
        address = sds.validate_source_entry(entry)
        expected = sds.fold(entry["form"])
        current = sorted(forms.get(address, ()))
        if current == [expected]:
            continue
        matches = [anchor for anchor, found in forms.items() if expected in found]
        suggestion = matches[0] if len(matches) == 1 and matches[0] != address else None
        failures.append(
            _failure(
                verse["book"],
                verse["chapter"],
                verse["verse"],
                entry,
                current,
                None if current else "no atom starts at this address",
                suggestion,
            )
        )
    return failures


def iter_marked_verses(*, sidecar_dir=None):
    """Check the maintained file set and yield each raw verse with SDS's marked copy.

    Every entry that no longer matches MAM-parsed plus is reported, with its
    verse, its address, its stored form and MAM's current form, after the last
    verse and before the iteration fails; a verse with such an entry is not
    yielded. Any other error stops the iteration where it occurs.
    """
    directory = source_directory() if sidecar_dir is None else sidecar_dir
    expected = {file_name(bk24id) for bk24id in bib_locales.ALL_BK24_IDS}
    actual = {path.name for path in directory.glob("*.json")}
    sds._require(
        actual == expected, "source sidecar file set is incomplete or extended"
    )
    failures = []
    for verse, bundle in iter_verses(sidecar_dir=directory, failures=failures):
        try:
            marked = sds.apply_sds(verse, bundle)
        except sds.SDSError:
            found = _verse_failures(verse, bundle)
            if not found:
                raise
            failures.extend(found)
            continue
        yield verse, marked
    sds._require(not failures, "source sidecar mismatch:\n" + "\n".join(failures))


def validate_complete_sidecar(*, sidecar_dir=None):
    """Check the maintained file set and match every entry to source Scripture."""
    for _ in iter_marked_verses(sidecar_dir=sidecar_dir):
        pass
