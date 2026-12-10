"""Derive near-Aleppo's availability from the index, MAM's notes and image alignment."""

import json
import re
import unicodedata
from bisect import bisect_left
from enum import Enum, auto
from itertools import groupby
from typing import NamedTuple

from mb_cmn import hebrew_verse_numerals
from near_aleppo import build_paths, doc_figures
from near_aleppo import phase2_templates as phase2
from near_aleppo import phase3_policies as phase3
from near_aleppo import phase5_readings as phase5
from py_misc import near_aleppo_params as nap

FIELD = "aleppo_availability"
EXTANT = "extant"
MISSING = "missing"
BEAM = "beam"
STATUSES = (EXTANT, BEAM, MISSING)

_CODEX = re.compile("כתר ארם צובה|הכתר")
_FROM_HERE = "מכאן ואילך"
_AFTER_IN_TARGET = re.compile(r'\(לאחר "([^"]+)"\)')
_PARTNER = re.compile(r'עד (\S+) ([א-ת"]+)[ ,]([א-ת"]+) אחרי התיבה "([^"]+)"')
_PSALM_HEADING = re.compile(r'עד סוף הכותרת למזמור ([א-ת"]+) \("([^"]+)"\)')
# MAM's book names in gap-end citations and the corresponding index names.
_CITED_BOOK = {'מל"ב': "2 Kgs", "ירמיהו": "Jer", "מיכה": "Mic", "זכריה": "Zech"}
_DATASET_BOOK = {name: book for book, name in doc_figures._INDEX_BOOK.items()}


class _Kind(Enum):
    RESUME = auto()
    MISSING_FROM_TARGET = auto()
    MISSING_INSIDE_TARGET = auto()
    MISSING_AFTER_TARGET = auto()
    TORN_START = auto()
    TORN_END = auto()


# MAM's clauses as the dataset carries them. Every coverage clause needs its own rule.
_CLAUSE_KINDS = {
    "כתר ארם צובה קיים מכאן ואילך": _Kind.RESUME,
    (
        'מכאן ואילך חסרים שלושה דפים בכתר ארם צובה (עד מל"ב י"ח י"ג אחרי '
        'התיבה "שָׁנָ֜ה"). יסוד הנוסח בחלק החסר הוא כתי"ל.'
    ): _Kind.MISSING_FROM_TARGET,
    "מכאן ואילך קיים בכתר ארם צובה.": _Kind.RESUME,
    (
        'מכאן ואילך (לאחר "נְאֻם־") חסרים שני דפים בכתר ארם צובה (עד ירמיהו '
        'ל"א ל"ד אחרי התיבה "נֹתֵ֥ן"). וגם הדף השלישי לאחריהם קרוע בחלקו. '
        'יסוד הנוסח בחלק החסר הוא כתי"ל.'
    ): _Kind.MISSING_INSIDE_TARGET,
    (
        "כתר ארם צובה קיים באופן חלקי מכאן ואילך. הדף קרוע בחלקו, והכתר שלם "
        "לגמרי רק החל מתיבת ה' ב\"וְאַתָּ֞ה אָמַ֤רְתָּ אֵלַי֙ אֲדֹנָ֣י "
        'יֱהֹוִ֔ה\'" (ל"ב כ"ה); היסוד לתיבות ולפסוקים החסרים בדף הקרוע בחלקו '
        'הוא כתי"ל.'
    ): _Kind.TORN_START,
    "מכאן ואילך כתר ארם צובה שלם.": _Kind.TORN_END,
    (
        "מכאן ואילך חסרים ארבעה דפים בכתר ארם צובה. חסרים סוף נבואת עמוס "
        "(ח'-ט'), נבואת עֹבדיה כולה (א'), נבואת יונה כולה (א'-ד'), ותחילת "
        "נבואת מיכה (א'-ה'; עד מיכה ה,א אחרי התיבה \"מִקֶּ֖דֶם\"). יסוד הנוסח "
        'בחלק החסר הוא כתי"ל.'
    ): _Kind.MISSING_FROM_TARGET,
    "כתר ארם צובה קיים מכאן ואילך.": _Kind.RESUME,
    (
        "מכאן ואילך חסרים ארבעה דפים בכתר ארם צובה. חסרים כאן סוף נבואת צפניה"
        " (ג'), נבואת חגי כולה (א'-ב'), ורוב נבואת זכריה מתחילתו (א'-ט'; עד "
        'זכריה ט,יז אחרי התיבה "דָּגָן֙"). יסוד הנוסח בחלק החסר הוא כתי"ל.'
    ): _Kind.MISSING_FROM_TARGET,
    (
        'מכאן ואילך חסר בכתר ארם צובה, עד סוף הכותרת למזמור כ"ה ("אֶשָּֽׂא") '
        "ועד בכלל"
    ): _Kind.MISSING_FROM_TARGET,
    "עד כאן נשמר כתר ארם צובה, ומכאן ואילך הוא חסר.": _Kind.MISSING_AFTER_TARGET,
}


class _Note(NamedTuple):
    clause: str
    start: int
    end: int


class _Mark(NamedTuple):
    status: str
    spans: tuple = ()


def atoms(text):
    """Return the letter and mark positions of each atom, as phase 3 counts them."""
    return phase3._atoms(text)


def selected_text(value, ref):
    """Project the dataset's Scripture, with the pointed ketiv where available."""
    return phase3._selected_text(doc_figures._with_mam_names(value, ref), ref)


def _keys(tmpl, ref, side):
    if side is None:
        return phase2.selected_keys(tmpl, ref)
    # A ketiv without a qere contributes nothing to the qere side. Phase 5's
    # in-place comparison does not read that side, so its table omits the entry.
    if tmpl["tmpl_name"] == phase5._KETIV_WITHOUT_QERE and side == phase5._QERE_SIDE:
        phase2.selected_keys(tmpl, ref)
        return ()
    return phase5._side_keys(tmpl, ref, side)


def _projection(cell, ref, side=None, *, reading_ranges=None):
    """Project Scripture and locate coverage-note targets in the projected text."""
    pieces, notes = [], []

    def walk(value, offset):
        if isinstance(value, list):
            for child in value:
                offset = walk(child, offset)
            return offset
        if isinstance(value, str):
            pieces.append(value)
            return offset + len(value)
        name = value["tmpl_name"]
        mam_name = doc_figures._mam_name(value)
        rule = phase2._RULES.get(mam_name)
        params = value.get("tmpl_params", {})
        if rule is None:
            raise AssertionError(f"{ref}: unknown availability template {name!r}")
        if rule.action != phase2._KEEP_KQ and name == mam_name:
            flags = params.keys() & nap.FLAGS
            if len(flags) > 1 or frozenset(params.keys() - flags) not in rule.keysets:
                raise AssertionError(f"{ref}: {name!r} has unexpected parameters")
        if rule.action in (phase2._KEEP_NOTE, phase2._KEEP_KQ):
            normalized = {**value, "tmpl_name": mam_name}
            keys = _keys(normalized, ref, side)
            start = offset
            for key in keys:
                offset = walk(params[key], offset)
            if rule.action == phase2._KEEP_KQ and reading_ranges is not None:
                reading_ranges.append((start, offset))
            if rule.action == phase2._KEEP_NOTE:
                bodies = ("2",)
                if name != mam_name:
                    nap.validate_baked_note(value)
                    bodies += (nap.MAM_NOTE,)
                for key in bodies:
                    for clause in phase3._clauses(params[key], ref):
                        if _FROM_HERE in clause and _CODEX.search(clause):
                            if clause not in _CLAUSE_KINDS:
                                raise AssertionError(
                                    f"{ref}: unrecognized Aleppo coverage clause: {clause}"
                                )
                            notes.append(_Note(clause, start, offset))
            return offset
        return walk(phase3._selected_text(value, ref), offset)

    walk(cell, 0)
    return "".join(pieces), notes


def atom_bounds(text):
    """Return each atom's half-open character range in a Scripture projection."""
    bounds = []
    for atom in atoms(text):
        last_letter, positions = atom[-1]
        combining = (
            pos for pos in positions if unicodedata.category(text[pos]) == "Mn"
        )
        last = max(combining, default=last_letter)
        bounds.append((atom[0][0], last + 1))
    return bounds


def _letters_and_marks(text):
    return "".join(c for c in text if unicodedata.category(c) in ("Lo", "Mn"))


def _atom_text(text, bounds, number):
    start, end = bounds[number - 1]
    return text[start:end]


def _edge(note, text, bounds, ref):
    """Return the first atom on the new side of the clause's boundary."""
    target = []
    for number, (start, end) in enumerate(bounds, 1):
        if start >= note.end or end <= note.start:
            continue
        if not (note.start <= start and end <= note.end):
            raise AssertionError(f"{ref}: coverage note target cuts atom {number}")
        target.append(number)
    if not target:
        raise AssertionError(f"{ref}: coverage note target has no atom")
    kind = _CLAUSE_KINDS[note.clause]
    if kind == _Kind.MISSING_AFTER_TARGET:
        return target[-1] + 1
    if kind == _Kind.MISSING_INSIDE_TARGET:
        name = _AFTER_IN_TARGET.search(note.clause)[1]
        hits = [
            number
            for number in target
            if _letters_and_marks(_atom_text(text, bounds, number))
            == _letters_and_marks(name)
        ]
        if len(hits) != 1 or hits[0] == target[-1]:
            raise AssertionError(
                f"{ref}: expected one named edge inside the note target"
            )
        return hits[0] + 1
    return target[0]


def _clause_mark(cell, text, note, ref):
    bounds = atom_bounds(text)
    count = len(bounds)
    edge = _edge(note, text, bounds, ref)
    kind = _CLAUSE_KINDS[note.clause]
    before, after = (MISSING, EXTANT)
    if kind in (
        _Kind.MISSING_FROM_TARGET,
        _Kind.MISSING_INSIDE_TARGET,
        _Kind.MISSING_AFTER_TARGET,
    ):
        before, after = EXTANT, MISSING
    if edge == 1:
        return _Mark(after)
    if edge == count + 1:
        return _Mark(before)
    for side in (phase5._KETIV_SIDE, phase5._QERE_SIDE):
        side_text, side_notes = _projection(cell, ref, side)
        side_bounds = atom_bounds(side_text)
        if (
            len(side_bounds) != count
            or [n.clause for n in side_notes] != [note.clause]
            or _edge(side_notes[0], side_text, side_bounds, ref) != edge
        ):
            raise AssertionError(
                f"{ref}: availability edge {edge} or atom count {count} differs "
                f"on the {side} side"
            )
    return _Mark(BEAM, ((1, edge - 1, before), (edge, count, after)))


class _IndexMarks:
    """Read page ranges and their gap flags in MAM's numbering."""

    def __init__(self):
        index = json.loads(build_paths.aleppo_index().read_text(encoding="utf-8"))
        self.rank = {name: i for i, name in enumerate(index["header"]["books"])}
        self.ranges = []
        self.before = {}
        self.after = {}
        for row in index["body"]:
            if not row.get("de_text_range"):
                continue
            start, end = (self.key(*ref) for ref in doc_figures.leaf_range(row))
            self.ranges.append((start, end))
            gaps = row["de_gap"]
            gaps = (gaps,) if isinstance(gaps, str) else (gaps or ())
            if "Before" in gaps:
                self.before[start] = row["de_start_whole"]
            if "After" in gaps:
                self.after[end] = row["de_end_whole"]

    def key(self, book, chapter, verse):
        return self.rank[book], int(chapter), int(verse)

    def status(self, key):
        if key is None:
            return MISSING
        if self.before.get(key) is False or self.after.get(key) is False:
            return BEAM
        return EXTANT if any(lo <= key <= hi for lo, hi in self.ranges) else MISSING


def _verses(book39):
    for chapter, verses in book39["chapters"].items():
        for verse, cells in verses.items():
            yield (chapter, verse), cells[2]


def _book_name(stem, book39):
    sub_book = book39["sub_book_name"]
    return stem if sub_book is None else f"{stem} {sub_book}"


def _observed_atoms(data, positions):
    """Read the aligned ranges on the torn leaf in manuscript order."""

    def locate(anchor):
        chapter, verse, ordinal, expected = anchor
        position, actual = positions[chapter, verse, ordinal]
        if actual != expected:
            raise AssertionError(f"Torn-leaf anchor {anchor!r} now has {actual!r}")
        return position

    previous_end = -1
    observed = {}
    for page in data["pages"].values():
        for column in page["columns"].values():
            for line in column.values():
                if line is None:
                    continue
                first, last = locate(line["first"]), locate(line["last"])
                if not previous_end < first <= last:
                    raise AssertionError(f"Out-of-order torn-leaf line: {line!r}")
                for position in range(first, last + 1):
                    observed[position] = EXTANT
                for anchor in line.get("partial", ()):
                    position = locate(anchor)
                    if not first <= position <= last or observed[position] != EXTANT:
                        raise AssertionError(
                            f"Invalid partly extant anchor: {anchor!r}"
                        )
                    observed[position] = BEAM
                previous_end = last
    return observed


def _mark_observed_verse(statuses, cell, ref):
    spans = []
    first = 1
    for status, group in groupby(statuses):
        end = first + sum(1 for _ in group)
        spans.append((first, end - 1, status))
        first = end
    if len(spans) == 1 and spans[0][2] != BEAM:
        return _Mark(spans[0][2])
    if len(spans) < 2:
        raise AssertionError(f"{ref}: a partly extant verse needs distinct spans")
    reading_edges = []
    for side in (phase5._KETIV_SIDE, phase5._QERE_SIDE):
        ranges = []
        text, _ = _projection(cell, ref, side, reading_ranges=ranges)
        atom_starts = [start for start, _ in atom_bounds(text)]
        if len(atom_starts) != len(statuses):
            raise AssertionError(f"{ref}: availability atom count differs on {side}")
        reading_edges.append(
            [
                (bisect_left(atom_starts, lo), bisect_left(atom_starts, hi))
                for lo, hi in ranges
            ]
        )
    if reading_edges[0] != reading_edges[1]:
        raise AssertionError(f"{ref}: ketiv and qere shift availability atom ordinals")
    return _Mark(BEAM, tuple(spans))


def _apply_torn_leaf_observations(cells, kinds, marks):
    """Use the manuscript alignment from MAM's start clause to the page turn."""
    (start,) = (ref for ref, kind in kinds.items() if kind == _Kind.TORN_START)
    (end,) = (ref for ref, kind in kinds.items() if kind == _Kind.TORN_END)
    if start[0] != end[0] or any(marks[ref].status != BEAM for ref in (start, end)):
        raise AssertionError(f"Unexpected torn-leaf clauses: {start}, {end}")

    positions, verse_ranges = {}, {}
    for ref, cell in cells.items():
        book, chapter, verse = ref
        if book != start[0] or not int(start[1]) <= int(chapter) <= int(end[1]):
            continue
        text = selected_text(cell, ref)
        bounds = atom_bounds(text)
        first = len(positions)
        for ordinal, (lo, hi) in enumerate(bounds, 1):
            consonants = "".join(c for c in text[lo:hi] if "א" <= c <= "ת")
            positions[int(chapter), int(verse), ordinal] = (
                first + ordinal - 1,
                consonants,
            )
        verse_ranges[ref] = range(first, len(positions))

    data = json.loads(build_paths.aleppo_torn_leaf().read_text(encoding="utf-8"))
    observed = _observed_atoms(data, positions)
    first_aligned = verse_ranges[start].start + marks[start].spans[-1][0] - 1
    if min(observed) != first_aligned:
        raise AssertionError(f"{start}: first photographed atom disagrees with MAM")
    last_aligned = max(observed)
    exceptions = {
        ref
        for ref, indices in verse_ranges.items()
        if indices.stop > verse_ranges[start].start and indices.start <= last_aligned
    }
    if end not in exceptions or (exceptions & kinds.keys()) != {start, end}:
        raise AssertionError(
            f"Unexpected coverage clauses in the aligned range starting at {start}"
        )
    for ref in exceptions:
        statuses = [
            observed.get(i, MISSING) if i <= last_aligned else marks[ref].status
            for i in verse_ranges[ref]
        ]
        marks[ref] = _mark_observed_verse(statuses, cells[ref], ref)
    return exceptions


def _number(numeral):
    return str(hebrew_verse_numerals.STR_TO_INT_DIC[numeral.replace('"', "")])


def _partner(clause):
    if match := _PARTNER.search(clause):
        book, chapter, verse, name = match.groups()
        return (
            _DATASET_BOOK[_CITED_BOOK[book]],
            _number(chapter),
            _number(verse),
        ), name
    if match := _PSALM_HEADING.search(clause):
        chapter, name = match.groups()
        return (_DATASET_BOOK["Ps"], _number(chapter), "1"), name
    if "אחרי התיבה" in clause or "עד סוף הכותרת" in clause:
        raise AssertionError(f"Unrecognized partner reference: {clause}")
    return None


def _check_partners(clauses, cells, marks):
    """Check the notes' far edges against the coverage clauses."""
    for ref, clause in clauses.items():
        partner = _partner(clause)
        if partner is None:
            continue
        other, name = partner
        text = selected_text(cells[other], other)
        bounds = atom_bounds(text)
        status, spans = marks[other]
        last_missing = (
            len(bounds)
            if status == MISSING
            else max((last for _, last, side in spans if side == MISSING), default=0)
        )
        if not last_missing or _letters_and_marks(
            _atom_text(text, bounds, last_missing)
        ) != _letters_and_marks(name):
            raise AssertionError(
                f"{ref}: partner {other} does not name its last missing atom "
                f"({last_missing}): {name}"
            )


def _check_whole_edges(index, ordered_keys, clauses, marks):
    previous_key = None
    for key, ref in ordered_keys:
        if ref in clauses:
            kind = _CLAUSE_KINDS[clauses[ref]]
            status = marks[ref].status
            if kind == _Kind.RESUME and status == EXTANT:
                valid = index.before.get(key) is True
            elif kind == _Kind.MISSING_FROM_TARGET and status == MISSING:
                valid = index.after.get(previous_key) is True
            else:
                valid = True
            if not valid:
                raise AssertionError(
                    f"{ref}: whole-verse clause has no whole index edge"
                )
        previous_key = key


def _entry(book39, rows):
    status = rows[0][1].status
    if any(mark.status != status for _, mark in rows):
        status = BEAM
    entry = {"sub_book_name": book39["sub_book_name"], "status": status}
    if status == BEAM:
        runs = []
        for mark, group in groupby(rows, key=lambda row: row[1]):
            refs = [ref for ref, _ in group]
            if mark.status == BEAM:
                runs.extend(_run(ref, ref, mark) for ref in refs)
            else:
                runs.append(_run(refs[0], refs[-1], mark))
        entry["verse_runs"] = runs
    return entry


def _run(first, last, mark):
    run = {"first": list(first), "last": list(last), "status": mark.status}
    if mark.spans:
        run["atom_spans"] = [
            {"first_atom": start, "last_atom": end, "status": status}
            for start, end, status in mark.spans
        ]
    return run


def book_entries(book):
    """Pair a file's book39s with their availability header entries."""
    header = book["header"]
    for book39, name, entry in zip(
        book["book39s"], header["sub_book_names"] or [None], header[FIELD], strict=True
    ):
        if book39["sub_book_name"] != name or entry["sub_book_name"] != name:
            raise AssertionError(f"Misordered Aleppo availability entry for {name!r}")
        yield book39, entry


def verse_runs(book39, entry):
    """Yield each run and the verse keys it covers, expanding book inheritance."""
    refs = [ref for ref, _ in _verses(book39)]
    if entry["status"] in (EXTANT, MISSING):
        yield _run(refs[0], refs[-1], _Mark(entry["status"])), refs
        return
    if entry["status"] != BEAM:
        raise AssertionError(f"Unknown Aleppo availability status {entry['status']!r}")
    positions = {ref: i for i, ref in enumerate(refs)}
    start = 0
    for run in entry["verse_runs"]:
        first = positions[tuple(run["first"])]
        stop = positions[tuple(run["last"])] + 1
        if first != start or stop <= first:
            raise AssertionError(f"Out-of-order Aleppo availability run {run}")
        yield run, refs[start:stop]
        start = stop
    if start != len(refs):
        raise AssertionError("Aleppo availability runs leave verses unmarked")


def derive(books):
    """Return availability headers for the finished books, keyed by file stem."""
    index = _IndexMarks()
    oracle = doc_figures._CodexIndex()
    cells, marks, base, clauses, kinds, ordered_keys = {}, {}, {}, {}, {}, []
    for stem, book in books.items():
        for book39 in book["book39s"]:
            name = _book_name(stem, book39)
            index_name = doc_figures._INDEX_BOOK[name]
            for (chapter, verse), cell in _verses(book39):
                ref = (name, chapter, verse)
                cells[ref] = cell
                key = (
                    index.key(index_name, chapter, verse)
                    if index_name in index.rank
                    else None
                )
                if key is not None:
                    ordered_keys.append((key, ref))
                base[ref] = index.status(key)
                text, notes = _projection(cell, ref)
                if len(notes) > 1:
                    raise AssertionError(f"{ref}: more than one Aleppo coverage clause")
                if notes:
                    note = notes[0]
                    clauses[ref] = note.clause
                    kinds[ref] = _CLAUSE_KINDS[note.clause]
                    marks[ref] = _clause_mark(cell, text, note, ref)
                else:
                    marks[ref] = _Mark(EXTANT if base[ref] == BEAM else base[ref])

    _check_partners(clauses, cells, marks)
    _check_whole_edges(index, sorted(ordered_keys), clauses, marks)
    exceptions = _apply_torn_leaf_observations(cells, kinds, marks)

    headers = {}
    for stem, book in books.items():
        entries = []
        for book39 in book["book39s"]:
            name = _book_name(stem, book39)
            refs = [(name, *ref) for ref, _ in _verses(book39)]
            for ref in refs:
                status = marks[ref].status
                if ref in exceptions and status == MISSING:
                    continue
                if (ref not in exceptions and status != base[ref]) or (
                    (status != MISSING) != oracle.extant(ref)
                ):
                    raise AssertionError(
                        f"{ref}: availability {status} disagrees with index {base[ref]}"
                    )
            entries.append(_entry(book39, [(ref[1:], marks[ref]) for ref in refs]))
        headers[stem] = entries
    return headers
