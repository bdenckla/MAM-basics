"""Lint the sidecar's record of shewas whose mark Ben's decisions changed.

Sheva-dagesh-sidecar/provenance/changed-shewas.json records each shewa whose mark the
sidecar changed by Ben's decision, from vocal to resting or from resting to vocal
(Sheva-dagesh-sidecar/README.md, “The resting shewa at Isaiah 53:12”). Ben chose the record
on 2026-12-18, answering session 304's decision 304-6: "304-6 A". Each record names a letter
by the address of its atom, as an entry gives it, and by its number in the atom, and gives
the mark before the change and the mark after it, each with whether an entry or SDS's rules
gave it.

The check finds that letter in MAM-parsed plus and checks that it is the recorded letter,
with a shewa; that SDS gives the shewa the mark recorded after the change; and that an entry
is at the address where the record says an entry gives that mark, and none where it says the
rules do. A Wikisource refresh that moves or changes the letter fails it, naming the record,
and so does an entry, added or removed, that the record does not account for.
"""

import json
import re

from mb_cmn import bib_locales
from phonetic_mam import sds, source_sidecar

_SCHEMA = "mam-sheva-dagesh-sidecar-changed-shewas-v1"
_RECORD_KEYS = {
    "book",
    "chapter",
    "verse",
    "path",
    "offset",
    "letter_number",
    "letter",
    "before",
    "after",
    "reason",
}
_MARKS = ("vocal", "resting")
_GIVERS = ("entry", "rules")
_COMMIT = re.compile(r"[0-9a-f]{40}")


def _records():
    path = source_sidecar.source_directory() / "provenance" / "changed-shewas.json"
    record = json.loads(path.read_text(encoding="utf-8"))
    assert set(record) == {"schema", "changed_shewas"}
    assert record["schema"] == _SCHEMA
    records = record["changed_shewas"]
    assert isinstance(records, list) and records, "no changed shewa is recorded"
    return records


def _check_shape(record):
    where = f'{record.get("book")} {record.get("chapter")}:{record.get("verse")}'
    assert set(record) == _RECORD_KEYS, where
    assert record["book"] in bib_locales.ALL_BK39_IDS, where
    assert isinstance(record["path"], list) and type(record["offset"]) is int, where
    assert sds.is_letter(record["letter"]) and len(record["letter"]) == 1, where
    assert isinstance(record["letter_number"], int) and record["letter_number"] > 0
    before, after = record["before"], record["after"]
    assert set(before) == {"first_commit", "last_commit", "mark", "by"}, where
    assert set(after) == {"commit", "mark", "by"}, where
    assert before["mark"] in _MARKS and after["mark"] in _MARKS, where
    assert before["mark"] != after["mark"], f"{where}: the mark did not change"
    assert before["by"] in _GIVERS and after["by"] in _GIVERS, where
    for commit in (before["first_commit"], before["last_commit"], after["commit"]):
        assert _COMMIT.fullmatch(commit), where
    assert isinstance(record["reason"], str) and record["reason"].strip(), where
    return where


def _marked_text(row, fragments):
    """The text that SDS's marked row has where the raw row has an atom's fragments."""
    parts = []
    for fragment in fragments:
        node = row
        for part in fragment.path:
            node = node[part]
        parts.append(node[fragment.offset : fragment.offset + len(fragment.text)])
    return "".join(parts)


def _letter(atom, number):
    letters = [cluster for cluster in sds.clusters(atom) if sds.is_letter(cluster[0])]
    return letters[number - 1] if number <= len(letters) else None


def test_recorded_changed_shewas_keep_their_marks():
    """Each record's letter has a shewa, and SDS gives it the mark after the change."""
    records = _records()
    wanted = {(r["book"], r["chapter"], r["verse"]) for r in records}
    books = [
        book for book in bib_locales.ALL_BK39_IDS if book in {w[0] for w in wanted}
    ]
    verses = {}
    for verse, bundle in source_sidecar.iter_verses(books=books):
        identity = (verse["book"], verse["chapter"], verse["verse"])
        if identity in wanted:
            verses[identity] = verse, bundle, sds.apply_sds(verse, bundle)
    failures = []
    for record in records:
        where = _check_shape(record)
        identity = (record["book"], record["chapter"], record["verse"])
        address = (tuple(record["path"]), record["offset"])
        where += f' path {json.dumps(record["path"])} offset {record["offset"]}'
        if identity not in verses:
            failures.append(f"{where}: no such verse in MAM-parsed plus")
            continue
        raw, bundle, marked = verses[identity]
        has_entry = any(
            sds.validate_source_entry(entry) == address for entry in bundle["entries"]
        )
        if has_entry != (record["after"]["by"] == "entry"):
            giver = "an entry gives" if not has_entry else "the rules give"
            failures.append(
                f"{where}: an entry is {'' if has_entry else 'not '}at this address,"
                f" but the record says {giver} the mark"
            )
        atoms, _ = sds._source_atoms(raw["row"])
        found = [
            (text, fragments) for anchor, fragments, text in atoms if anchor == address
        ]
        if not found:
            failures.append(f"{where}: no atom starts at this address")
        for text, fragments in found:
            letter = _letter(text, record["letter_number"])
            shown = f'{where}, letter {record["letter_number"]} of «{text}»'
            if letter is None or letter[0] != record["letter"]:
                failures.append(
                    f'{shown}: not the recorded letter «{record["letter"]}»'
                )
            elif sds.SHEVA not in letter:
                failures.append(f"{shown}: no longer has a shewa")
            else:
                supplied = _letter(
                    _marked_text(marked["row"], fragments), record["letter_number"]
                )
                mark = "vocal" if sds.SHEVA_NA in supplied else "resting"
                if mark != record["after"]["mark"]:
                    failures.append(
                        f'{shown}: SDS gives the shewa {mark}, not {record["after"]["mark"]}'
                    )
    assert not failures, "\n".join(failures)
