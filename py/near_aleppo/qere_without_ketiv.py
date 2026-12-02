"""Apply recorded body encodings beside unchanged qere-without-ketiv calls.

Each record names its whole qere and one body template. The walk selects only
Scripture fields, excluding note bodies and apparatus alternatives. The additional
template immediately precedes the original call in the same sequence, without an
inserted separator. Artificial carriers describe marks, never ketiv letters.

Loading the records also checks their characters, under Ben's rule "A transcription
declares its character set" (a section of his common instruction body, whose
canonical copy is dot-Codex/user-wide-AGENTS.md). `_FIELD_REGIONS` gives each field
of a record the region of the Aleppo Codex's page that it transcribes, or None, and
`records()` fails on any character of a region's text outside the set that
in/near-aleppo/character-sets.json declares for that region.
"""

import copy
import json
from collections import Counter, defaultdict

from mb_cmn import bib_locales as tbn
from mb_cmn import character_sets
from mb_cmn import mam_bknas_and_std_bknas
from near_aleppo import build_paths
from near_aleppo import phase2_templates as phase2
from py_misc import orphan_marks

QERE_TEMPLATE = "קרי ולא כתיב"
BODY_NAMES = {
    "marks-with-space": orphan_marks.MARKS_WITHOUT_LETTER,
    "marks-without-space": orphan_marks.MARKS_WITHOUT_LETTER_OR_SPACE,
    "space-without-marks": orphan_marks.SPACE_WITHOUT_MARKS,
}

# The two regions of the Aleppo Codex's page that the records transcribe, as
# in/near-aleppo/character-sets.json names them.
_BODY_TEXT = "body text"
_MARGIN = "marginal qere notes"

# The region of each field that a record may hold, or None for a value that no page
# supplies. A list's items are named with "[]". Where a field is an object in one record
# and null or a flag in another, both the field and its children are named. A field
# missing here fails the check until it is given its region or None.
_FIELD_REGIONS = {
    # The marks that Ben read in the body text: the body template's payload, on
    # artificial carriers, and at Judges 20:13 the historical review's mark groups,
    # bare and carried by spaces for display.
    "intended_encoding.template.tmpl_params.1": _BODY_TEXT,
    "reading.mark_groups[]": _BODY_TEXT,
    "reading.display_text": _BODY_TEXT,
    # The marginal qere note's words, one to a line, some letters inferred.
    "reading.marginal_qere_note.inferred_lines[]": _MARGIN,
    # MAM's forms, quoted for comparison: the qere, which the build checks against
    # the unchanged qere call, and a reviewed MAM note.
    "reading.qere": None,
    "reading.reviewed_mam_note.quotation": None,
    # Names and categorical values: the template's name, and marks named in English.
    "intended_encoding.kind": None,
    "intended_encoding.template.tmpl_name": None,
    "reading.line_position": None,
    "reading.below_marks[]": None,
    "reading.below_marks_present[]": None,
    "reading.marks_present[]": None,
    "reading.room_for_below_mark_names[]": None,
    "reading.spacing_hypothesis.status": None,
    "reading.room_for_qere_letters.status": None,
    "reading.orphan_xolam_dot.status": None,
    "romanized[]": None,
    # Prose: explanations, observations, assessments, hypotheses and decisions.
    "intended_encoding.explanation": None,
    "observation": None,
    "documentation_notes[]": None,
    "reading.display_convention": None,
    "reading.masorah_circle_position": None,
    "reading.space_assessment": None,
    "reading.below_mark_position": None,
    "reading.spacing_hypothesis.text": None,
    "reading.below_marks_omission_assessment.text": None,
    "reading.source_note_assessment": None,
    "reading.room_for_qere_letters.assessment": None,
    "reading.orphan_xolam_dot.assessment": None,
    "reading.orphan_xolam_dot.decision": None,
    "reading.marginal_qere_note.damage_description": None,
    # Flags.
    "reading.letters_present": None,
    "reading.qere_letters_present": None,
    "reading.pointing_present": None,
    "reading.dagesh_present": None,
    "reading.space_above_marks": None,
    "reading.masorah_circle_present": None,
    "reading.room_for_qere_letters": None,
    "reading.room_for_qere_below_marks": None,
    "reading.agreement_with_mam_note": None,
    "reading.maqaf_extends_into_space": None,
    "reading.marginal_qere_note.partly_obscured_by_damage": None,
    "reading.marginal_qere_note.some_letters_inferred": None,
    "reading.marginal_qere_note.cause_unknown": None,
    # Provenance, dates and identifiers.
    "id": None,
    "reference[]": None,
    "reading.manuscript": None,
    "reading.basis": None,
    "reading.recorded_date": None,
    "reading.line_position_basis": None,
    "reading.space_assessment_basis": None,
    "reading.masorah_circle_basis": None,
    "reading.spacing_hypothesis.attribution": None,
    "reading.below_marks_omission_assessment.attribution": None,
    "reading.orphan_xolam_dot.attribution": None,
    "reading.reviewed_mam_note.reviewed_date": None,
    "crop.filename": None,
    "crop.source_screenshot": None,
    "crop.marginal_qere_note.filename": None,
    "crop.marginal_qere_note.source_screenshot": None,
    # A null where the record has no assessment, decision, reading or crop yet.
    "intended_encoding": None,
    "intended_encoding.template": None,
    "reading": None,
    "crop": None,
}


def build_reference(reference):
    book, chapter, verse = reference
    ref_book = tbn.ordered_short_dash_full_24(tbn.bk24id(book))
    pairs = {
        value: key for key, value in mam_bknas_and_std_bknas.MAM_HBNP_TO_BK39ID.items()
    }
    sub_book = pairs[book][1]
    if sub_book is not None:
        ref_book += " " + sub_book
    return ref_book, str(chapter), str(verse)


def validate_encoding(row):
    """Validate the stored body shape independently of the qere's marks."""
    encoding = row["intended_encoding"]
    if encoding is None:
        return
    if set(encoding) != {"kind", "explanation", "template"}:
        raise AssertionError(f"{row['id']}: unexpected body-encoding fields")
    if encoding["kind"] not in BODY_NAMES:
        raise AssertionError(f"{row['id']}: unknown body classification")
    template = encoding["template"]
    if template is None:  # An explicitly pending manuscript-reading decision.
        return
    if template["tmpl_name"] != BODY_NAMES[encoding["kind"]]:
        raise AssertionError(
            f"{row['id']}: body template disagrees with classification"
        )
    orphan_marks.validate_body(template, row["id"])


def records():
    path = build_paths.input_dir() / "qere-without-ketiv-readings.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if set(data) != {"format", "cases"} or data["format"] != (
        "near-aleppo-qere-without-ketiv-readings-v4"
    ):
        raise AssertionError(f"{path}: unsupported body-record format")
    rows = data["cases"]
    if not isinstance(rows, list) or not rows:
        raise AssertionError(f"{path}: no body records")
    for row in rows:
        validate_encoding(row)
    check_characters(rows)
    return rows


def check_characters(rows):
    """Fail on a character of the records' page text outside its region's set."""
    path = build_paths.input_dir() / "character-sets.json"
    sets = character_sets.load(path)
    used = {region for region in _FIELD_REGIONS.values() if region is not None}
    if used != set(sets):
        raise AssertionError(
            f"{path} declares the regions {sorted(sets)}; the fields use {sorted(used)}"
        )
    texts = list(region_texts(rows))
    if not texts:
        raise AssertionError("No record holds text of a region of the page")
    failures = [
        f"{row['id']} {field}: {character_sets.describe(char)} x{count}"
        for row, field, region, text in texts
        for char, count in sorted(character_sets.outside(text, sets[region]).items())
    ]
    if failures:
        raise AssertionError(
            f"Characters outside the sets that {path} declares:\n" + "\n".join(failures)
        )


def region_texts(rows):
    """Each text of the records in a region of the page, as (row, field, region, text).

    Raises AssertionError on a field that _FIELD_REGIONS does not name, and on a value of
    a region that is not a string.
    """
    for row in rows:
        for field, value in _leaves(row, ""):
            if field not in _FIELD_REGIONS:
                raise AssertionError(f"{row['id']}: {field} has no region or None")
            region = _FIELD_REGIONS[field]
            if region is None:
                continue
            if not isinstance(value, str):
                raise AssertionError(f"{row['id']}: {field} is not a string")
            yield row, field, region, value


def _leaves(value, field):
    """Each (field, value) of a record's values that is neither an object nor a list."""
    if isinstance(value, dict):
        for key, child in value.items():
            yield from _leaves(child, f"{field}.{key}" if field else key)
    elif isinstance(value, list):
        for child in value:
            yield from _leaves(child, field + "[]")
    else:
        yield field, value


class BodyEncodings:
    """Apply each authored body encoding once and record its population."""

    def __init__(self):
        self.by_verse = {}
        self.used = set()
        self.counts = Counter()
        self.sites = defaultdict(set)
        for row in records():
            ref = build_reference(row["reference"])
            if ref in self.by_verse:
                raise AssertionError(f"Duplicate body record: {ref}")
            self.by_verse[ref] = row

    def apply(self, cell, ref):
        row = self.by_verse.get(ref)
        if row is None or row["intended_encoding"] is None:
            return cell
        template = row["intended_encoding"]["template"]
        if template is None:
            return cell
        found = 0

        def walk(value):
            nonlocal found
            if isinstance(value, str):
                return value
            if isinstance(value, list):
                return [child for item in value for child in expand(item)]
            return phase2._simplify(expand(value))

        def expand(value):
            nonlocal found
            if isinstance(value, (str, list)):
                return [walk(value)]
            name = value["tmpl_name"]
            rule = phase2._RULES.get(name)
            if rule is None:
                raise AssertionError(f"{ref}: unknown template {name!r}")
            if name == QERE_TEMPLATE:
                qere = row["reading"]["qere"]
                if value != {
                    "tmpl_name": QERE_TEMPLATE,
                    "tmpl_params": {"1": "[" + qere + "]", "2": qere},
                }:
                    raise AssertionError(
                        f"{ref}: reconcile the whole qere call with {qere!r}"
                    )
                found += 1
                return [copy.deepcopy(template), value]
            if rule.action in (phase2._KEEP_NOTE, phase2._KEEP_KQ):
                for key in phase2.selected_keys(value, ref):
                    value["tmpl_params"][key] = walk(value["tmpl_params"][key])
            elif rule.action == phase2._CARRIERS:
                phase2.carriers_text(value, ref)
            elif name == orphan_marks.SPACE_WITHOUT_MARKS:
                orphan_marks.validate_space(value, ref)
            elif rule.action in (phase2._VERBATIM, phase2._COLLAPSE_WORD):
                if frozenset(value.get("tmpl_params", {})) not in rule.keysets:
                    raise AssertionError(f"{ref}: unexpected {name!r} parameters")
            else:
                raise AssertionError(f"{ref}: unresolved template {name!r}")
            return [value]

        cell = walk(cell)
        if found != 1 or ref in self.used:
            raise AssertionError(f"{ref}: expected one unused qere site, found {found}")
        self.used.add(ref)
        label = "qere-without-ketiv body: " + row["intended_encoding"]["kind"]
        self.counts[label] += 1
        self.sites[label].add(ref)
        return cell

    def finish(self):
        expected = {
            ref
            for ref, row in self.by_verse.items()
            if row["intended_encoding"] is not None
            and row["intended_encoding"]["template"] is not None
        }
        if self.used != expected:
            raise AssertionError(
                f"Unapplied body records: {sorted(expected - self.used)}"
            )
