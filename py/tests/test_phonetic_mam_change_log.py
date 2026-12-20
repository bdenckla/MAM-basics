"""Differential check of Phonetic MAM's change log against its two boundaries.

For every published release, ``gh-pages/phonetic-mam/change-log/<name>.json`` carries the
edits that turn its old boundary into its new one: per verse, the display's rows and the
atoms' generic forms with SDS's marks. Applied to the old boundary's stored snapshot, they
must give the new boundary independently: the next stored snapshot, or for unpinned-latest
the tracked Phonetic-MAM release with the marks that SDS computes now. A verse the log does
not name must be the same on both sides. So a release whose log is stale fails, as does a
log that leaves a change out or names one that did not happen.
"""

import json

from phonetic_mam import change_log
from phonetic_mam import change_log_store as store


def _apply(old, edits, field):
    result = list(old)
    for edit in sorted(edits, key=lambda e: e["old_start"], reverse=True):
        result[edit["old_start"] : edit["old_end"]] = edit[field]
    return result


def _marks(layer, key):
    record = layer.get(key)
    atoms = [] if record is None else record["atoms"]
    return [
        {"generic": a["generic"], "states": a["states"]}
        for a in map(change_log.atom_record, atoms)
    ]


def _check(record, old_side, new_side):
    _, old_books, old_layer = old_side
    _, new_books, new_layer = new_side
    old_rows = change_log._display_rows(old_books)
    new_rows = change_log._display_rows(new_books)
    named = {}
    for verse in record["verses"]:
        named[(verse["book"], verse["chapter"], verse["verse"])] = verse
    keys = set(old_rows) | set(new_rows) | set(old_layer) | set(new_layer)
    assert set(named) <= keys
    for key in keys:
        verse = named.get(key, {"row_edits": [], "sd_edits": []})
        rows = _apply(old_rows.get(key, []), verse["row_edits"], "new_rows")
        assert rows == new_rows.get(key, []), (record["release"], key)
        marks = _apply(_marks(old_layer, key), verse["sd_edits"], "new_atoms")
        assert marks == _marks(new_layer, key), (record["release"], key)


def test_each_release_turns_its_old_boundary_into_its_new_one():
    manifest = store.load_manifest()
    directory = change_log.change_log_dir()
    pairs = [(name, old, new) for name, old, new in store.releases(manifest)]
    pairs.append((change_log.UNPINNED, manifest["boundaries"][-1], None))
    assert pairs
    for name, old, new in pairs:
        record = json.loads((directory / f"{name}.json").read_text(encoding="utf-8"))
        assert record["old"]["commit"] == old["commit"]
        old_side = change_log._side_from_snapshot(old)
        if new is None:
            assert record["new"]["commit"] is None
            new_side = change_log._current_side()
        else:
            assert record["new"]["commit"] == new["commit"]
            new_side = change_log._side_from_snapshot(new)
        _check(record, old_side, new_side)
