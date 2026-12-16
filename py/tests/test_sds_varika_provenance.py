"""Lint the sidecar's record of four varika shewas, and the varika policy in its entries.

Sheva-dagesh-sidecar/provenance/varika-shewas.json records the four shewas that
SDS's varika rule made vocal where the sidecar had them resting before the rule
(Sheva-dagesh-sidecar/README.md, “The four varika shewas”). Each record names a
letter by the address of its atom, as an entry gives it, and by its number in
the atom. The first check finds that letter in MAM-parsed plus and checks that
it is the recorded letter, with a varika and a shewa, and that SDS marks the
shewa vocal. A Wikisource refresh that moves or changes one of the four fails
it, naming the record.

The second check covers Ben's policy of 2026-12-16 where SDS's rules cannot:
the varika rule makes every varika shewa without an entry vocal, so only an
entry could mark one resting, and no entry may.
"""

import datetime
import json
import re

from mb_cmn import bib_locales
from phonetic_mam import sds, source_sidecar

_SCHEMA = "mam-sheva-dagesh-sidecar-varika-shewas-v1"
_RECORD_KEYS = {
    "book",
    "chapter",
    "verse",
    "path",
    "offset",
    "letter_number",
    "letter",
    "before_varika_rule",
    "since_varika_rule",
    "reason",
    "varika_absent_in",
    "varika_present_in",
}
_COPY_KEYS = {"repository", "path", "commit", "committed"}
_COMMIT = re.compile(r"[0-9a-f]{40}")


def _records():
    path = source_sidecar.source_directory() / "provenance" / "varika-shewas.json"
    record = json.loads(path.read_text(encoding="utf-8"))
    assert set(record) == {"schema", "varika_shewas"}
    assert record["schema"] == _SCHEMA
    records = record["varika_shewas"]
    assert isinstance(records, list) and records, "no varika shewa is recorded"
    return records


def _committed(copy, where):
    """The commit time of a public copy of MAM's text, which must name its offset."""
    assert set(copy) == _COPY_KEYS, where
    assert _COMMIT.fullmatch(copy["commit"]), where
    when = datetime.datetime.fromisoformat(copy["committed"])
    assert when.tzinfo is not None, f"{where}: a commit time without its offset"
    return when


def _check_shape(record):
    where = f'{record.get("book")} {record.get("chapter")}:{record.get("verse")}'
    assert set(record) == _RECORD_KEYS, where
    assert record["book"] in bib_locales.ALL_BK39_IDS, where
    assert isinstance(record["path"], list) and type(record["offset"]) is int, where
    assert sds.is_letter(record["letter"]) and len(record["letter"]) == 1, where
    assert isinstance(record["letter_number"], int) and record["letter_number"] > 0
    before, since = record["before_varika_rule"], record["since_varika_rule"]
    assert set(before) == {"commit", "mark", "by"}, where
    assert before["mark"] == "resting" and before["by"] in ("entry", "rules"), where
    assert set(since) == {"commit", "mark"} and since["mark"] == "vocal", where
    assert _COMMIT.fullmatch(before["commit"]) and _COMMIT.fullmatch(since["commit"])
    assert record["reason"] == (
        "Ben's policy of 2026-12-16, which SDS's varika rule carries out"
    ), where
    absent = _committed(record["varika_absent_in"], where)
    present = _committed(record["varika_present_in"], where)
    assert absent < present, f"{where}: the varika is present before it is absent"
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


def test_recorded_varika_shewas_are_still_vocal():
    """Each record's letter has a varika and a shewa, and SDS marks the shewa vocal."""
    records = _records()
    wanted = {(r["book"], r["chapter"], r["verse"]) for r in records}
    books = [
        book for book in bib_locales.ALL_BK39_IDS if book in {w[0] for w in wanted}
    ]
    verses = {}
    for verse, bundle in source_sidecar.iter_verses(books=books):
        identity = (verse["book"], verse["chapter"], verse["verse"])
        if identity in wanted:
            verses[identity] = verse, sds.apply_sds(verse, bundle)
    failures = []
    for record in records:
        where = _check_shape(record)
        identity = (record["book"], record["chapter"], record["verse"])
        address = (tuple(record["path"]), record["offset"])
        where += f' path {json.dumps(record["path"])} offset {record["offset"]}'
        if identity not in verses:
            failures.append(f"{where}: no such verse in MAM-parsed plus")
            continue
        raw, marked = verses[identity]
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
            elif sds.VARIKA not in letter or sds.SHEVA not in letter:
                failures.append(f"{shown}: no longer has both a varika and a shewa")
            elif sds.SHEVA_NA not in _letter(
                _marked_text(marked["row"], fragments), record["letter_number"]
            ):
                failures.append(f"{shown}: SDS does not mark the shewa vocal")
    assert not failures, "\n".join(failures)


def test_no_entry_marks_a_varika_shewa_resting():
    """Ben's policy of 2026-12-16: every varika shewa is vocal, in entries too."""
    failures = []
    count = 0
    for bk24id in bib_locales.ALL_BK24_IDS:
        for book, by_verse in source_sidecar.read_file(bk24id).items():
            for (chapter, verse), entries in sorted(by_verse.items()):
                for entry in entries:
                    count += 1
                    letters = [
                        cluster
                        for cluster in sds.clusters(entry["form"])
                        if sds.is_letter(cluster[0])
                    ]
                    for number, letter in enumerate(letters, 1):
                        if sds.VARIKA in letter and sds.SHEVA in letter:
                            failures.append(
                                f'{book} {chapter}:{verse} path {json.dumps(entry["path"])}'
                                f' offset {entry["offset"]}: entry «{entry["form"]}» marks'
                                f" letter {number}'s varika shewa resting"
                            )
    assert count, "the sidecar has no entries"
    assert not failures, "\n".join(failures)
