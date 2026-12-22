"""Each declared transcription holds only the characters of its regions' sets.

Ben's rule "A transcription declares its character set", a section of his common instruction
body (its canonical copy is `dot-Codex/user-wide-AGENTS.md`), asks each transcription of page
images to declare the fixed set of characters of each region of its pages, and asks a check
to fail on any character outside it. `mb_cmn.character_sets` reads the declarations. This lint
is the check for the transcriptions that no generator or check of their own holds to their
sets:

- the BHQ Job review's quirk records, `py/author_boj_qr/`, whose sets
  `book-of-job/character-sets.json` declares;
- the printed forms of the stress-helper comparison, `in/stress-helpers/`, whose set
  `in/stress-helpers/character-sets.json` declares.
"""

from author_boj_util.job_quirkrecs import RAW_QUIRKRECS
from author_site import stress_helper_comparison
from mb_cmn import character_sets
from mb_cmn.paths import repo_root

# The region of every key that a quirk record may hold, or None for a value that no page
# supplies: Ben's review prose, locations, identifiers, links, and settings of the pages that
# show the records. A key missing here fails the lint until it is given its region.
_QUIRKREC_KEY_REGIONS = {
    "qr-lc-proposed": "forms",
    "qr-ac-proposed": "forms",
    "qr-bhq": "forms",
    "qr-consensus": "forms",
    "qr-consensus-ketiv": "forms",
    "qr-intermediate": "forms",
    "qr-what-is-weird": None,
    "qr-generic-comment": None,
    "qr-bhq-comment": None,
    "qr-footnotes": None,
    "qr-uxlc-needs-fix": None,
    "qr-lc-q": None,
    "qr-cv": None,
    "qr-word-id": None,
    "qr-n_of_m_for_this_word": None,
    "qr-lc-loc": None,
    "qr-ac-loc": None,
    "qr-noted-by": None,
    "qr-noted-by-mam": None,
    "qr-noted-by-uxlc": None,
    "qr-uxlc-change-url": None,
    "qr-uxlc-position-within-verse": None,
    "qr-cam1753-page-url": None,
    "qr-highlight": None,
    "qr-highlight-lc-proposed": None,
    "qr-highlight-ac-proposed": None,
    "qr-highlight-consensus": None,
    "qr-ignore-g3yh-diff": None,
    "qr-ignore-g3yh-diff-in-consensus": None,
    "qr-extra-letter-spacing": None,
}


def quirkrec_texts():
    """Each quirk record's text in a region, as (record, key, region, text).

    Raises KeyError on a key that `_QUIRKREC_KEY_REGIONS` does not list, and TypeError on a
    region's value that is not a string.
    """
    for record in RAW_QUIRKRECS:
        for key, value in record.items():
            if key not in _QUIRKREC_KEY_REGIONS:
                raise KeyError(f"{record['qr-cv']}: {key} has no region or None")
            region = _QUIRKREC_KEY_REGIONS[key]
            if region is None:
                continue
            if not isinstance(value, str):
                raise TypeError(f"{record['qr-cv']}: {key} is not a string")
            yield record, key, region, value


def check_quirkrecs(sets_path):
    """Every character outside its region's set, as lines naming record, key and character."""
    sets = character_sets.load(sets_path)
    used = {region for region in _QUIRKREC_KEY_REGIONS.values() if region}
    assert used == set(sets), f"regions used {sorted(used)}, declared {sorted(sets)}"
    failures = []
    count = 0
    for record, key, region, text in quirkrec_texts():
        count += 1
        where = record["qr-cv"]
        if "qr-word-id" in record:
            where += f" {record['qr-word-id']}"
        for ch, n in sorted(character_sets.outside(text, sets[region]).items()):
            failures.append(f"{where} {key}: {character_sets.describe(ch)} x{n}")
    assert count, "no quirk-record text was checked"
    return failures


def test_bhq_job_quirk_records_hold_only_their_declared_characters():
    """The quirk records' forms hold only the characters that their region admits."""
    failures = check_quirkrecs(repo_root() / "book-of-job" / "character-sets.json")
    assert not failures, "\n".join(failures)


# The region of every key that a stress-helper record may hold, or None for a value that no
# page supplies: MAM's form, quoted for comparison; prose, such as the notes and a record's
# location; identifiers, pages, scans, crops and links; and the renderer's vocabulary. The
# keys of common.json, of an edition's file around its records and of a record's notes are
# in no region either: the coverage prose, the edition's credit line, which is composed for
# the page rather than copied from it, and a note's prose, link and label. A key missing
# from these tables fails the lint until it is given its region or None.
_STRESS_HELPER_COMMON_KEYS = {"coverage"}
_STRESS_HELPER_EDITION_KEYS = {"edition_credit", "differences"}
_STRESS_HELPER_KEY_REGIONS = {
    "printed": "printed",
    "mam": None,
    "book": None,
    "chapter": None,
    "verse": None,
    "atom": None,
    "strand": None,
    "location": None,
    "category": None,
    "batch": None,
    "page": None,
    "page_section": None,
    "scan": None,
    "crops": None,
    "crop_labels": None,
    "counterparts": None,
    "case": None,
    "notes": None,
    "verse_href": None,
}
_STRESS_HELPER_NOTE_KEYS = {"text", "href", "label", "disclosure"}
_STRESS_HELPER_COUNTERPART_KEYS = {"mark", "page", "scan", "crops"}


def _stress_helper_dir():
    return repo_root() / "in" / stress_helper_comparison.DIRECTORY


def _expect_known(keys, known, where):
    unknown = sorted(set(keys) - known)
    if unknown:
        raise KeyError(f"{where}: {unknown} have no region or None")


def stress_helper_texts():
    """Each stress-helper record's text in a region, as (where, key, region, text).

    Reads the inputs through `stress_helper_comparison.load_inputs`, as the renderer does.
    Raises KeyError on a key that the tables above do not list, and TypeError on a region's
    value that is not a string.
    """
    common, inputs = stress_helper_comparison.load_inputs(_stress_helper_dir())
    _expect_known(common, _STRESS_HELPER_COMMON_KEYS, "common.json")
    for edition_id, data in inputs.items():
        _expect_known(data, _STRESS_HELPER_EDITION_KEYS, f"{edition_id}.json")
        for record in data["differences"]:
            where = (
                f"{edition_id} {record['book']} {record['chapter']}:{record['verse']}"
            )
            for detail in ("atom", "strand", "location"):
                if detail in record:
                    where += f" {detail} {record[detail]}"
            _expect_known(record, set(_STRESS_HELPER_KEY_REGIONS), where)
            for note in record.get("notes", ()):
                _expect_known(note, _STRESS_HELPER_NOTE_KEYS, f"{where} note")
            for counterpart in record.get("counterparts", {}).values():
                _expect_known(
                    counterpart, _STRESS_HELPER_COUNTERPART_KEYS, f"{where} counterpart"
                )
            for key, value in record.items():
                region = _STRESS_HELPER_KEY_REGIONS[key]
                if region is None:
                    continue
                if not isinstance(value, str):
                    raise TypeError(f"{where}: {key} is not a string")
                yield where, key, region, value


def check_stress_helpers(sets_path):
    """Every character outside its region's set, as lines naming record, key and character."""
    sets = character_sets.load(sets_path)
    used = {region for region in _STRESS_HELPER_KEY_REGIONS.values() if region}
    assert used == set(sets), f"regions used {sorted(used)}, declared {sorted(sets)}"
    failures = []
    count = 0
    for where, key, region, text in stress_helper_texts():
        count += 1
        for ch, n in sorted(character_sets.outside(text, sets[region]).items()):
            failures.append(f"{where} {key}: {character_sets.describe(ch)} x{n}")
    assert count, "no stress-helper text was checked"
    return failures


def test_stress_helper_printed_forms_hold_only_their_declared_characters():
    """The stress-helper comparison's printed forms hold only their region's characters."""
    failures = check_stress_helpers(_stress_helper_dir() / "character-sets.json")
    assert not failures, "\n".join(failures)
