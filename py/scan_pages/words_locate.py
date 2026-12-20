"""Write the word index's files with the word locator: ``main_scan_pages.py words``.

doc/scan-pages.md, "Word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun",
5.2, is the design. ``sd_editions.word_locator.locate_page`` runs unchanged on every page
that has a page record, or on the pages named; OCR reads the page (``words_ocr``, 5.7; Ben's
296-8 A of 2026-12-18); and ``words_settle`` gives each word one label and its box from the
two (5.8; Ben's 313-5 A of 2026-12-20), which are written as ``scan_pages.words`` defines
them. It reads the scans, ``in/scan-pages/``, ``in/tessdata/`` and MAM-parsed, and never
MAM-private.

A change to the locator, to the OCR pass or its model, or to a scan, owes a rerun of the
pages it affects, with the diff read; a refresh of MAM's text does not (Ben's answer to
session 288's decision 288-2, "A").
"""

import subprocess
import time
from collections import Counter

from mb_cmn import paths
from mb_cmn.git_process import git_command
from scan_pages import words
from scan_pages import words_ocr
from scan_pages import words_settle
from sd_editions import word_locator

COMMAND = "py/main_scan_pages.py words"
# Where the page index puts an atom on a page twice, the second slot's atom number is raised
# by this much for the locator, and the third's by twice this (``_SlotTexts``).
REPEAT_STEP = 10_000
# How often a run writes the pages it has located so far.
SAVE_EVERY = 100
_COST_FLAG = "its page's alignment cost per atom is "
# The locator's flags on a word, beside its 'width ... of the prediction', each a doubt.
_LOCATOR_FLAGS = (
    "its line has unmatched ink or an unplaced atom",
    "merged with a neighbour that no maqaf joins",
)


class _SlotTexts(word_locator.Texts):
    """The locator's ``Texts``, giving each repeat of an atom on a page a key of its own.

    ``locate_page`` keys the words it places by (book, chapter, verse, atom), so where the
    page index puts an atom on a page twice, as on the Simanim Tiqqun's C265.jpg, it would
    keep only the later box. Here the repeat's atom number is raised by ``REPEAT_STEP``;
    its letters and maqaf link, which are all that the alignment reads of an atom, are
    unchanged, so every box is the one the locator draws.
    """

    def page_units(self, edition, page):
        units, seen = [], Counter()
        for unit in super().page_units(edition, page):
            atom = unit["bkid"], unit["c"], unit["v"], unit["p"]
            if unit["p"] >= REPEAT_STEP:
                raise ValueError(f"{edition} {page}: atom number {unit['p']} too high")
            units.append({**unit, "p": unit["p"] + seen[atom] * REPEAT_STEP})
            seen[atom] += 1
        return units


def _doubts(flags, page_flags):
    """Whether the locator doubts a word's box, from its flags on the word and the page."""
    doubt = False
    for flag in flags:
        if flag in page_flags:
            continue
        if flag in _LOCATOR_FLAGS or (
            flag.startswith("width ") and flag.endswith(" of the prediction")
        ):
            doubt = True
        else:
            raise ValueError(f"unknown word locator flag {flag!r}")
    return doubt


def _cost(model):
    """Whether the locator flags the whole page: its alignment cost per atom is at least
    five times its edition's typical cost, as on a page scanned upside down."""
    if any(not flag.startswith(_COST_FLAG) for flag in model["flags"]):
        raise ValueError(f"unknown word locator page flag in {model['flags']!r}")
    return bool(model["flags"])


def _row(slot, label, line, box, other):
    return [
        slot["bkid"],
        slot["c"],
        slot["v"],
        slot["p"],
        label,
        line,
        box,
        other,
        slot["kq"],
    ]


def _read(reader, edition, model, expected, size, progress, where):
    """OCR's reading of the page and its counted box for each slot; (None, Nones) where OCR
    fails, so that the locator's boxes are weighed alone."""
    try:
        ocr = reader.read_page(model["gray"], model["column"], edition)
        placed = words_ocr.align(ocr, expected, edition)
        return ocr, words_ocr.counted(placed, expected, edition, size)
    except Exception as error:  # pylint: disable=broad-exception-caught
        progress(f"{where}: OCR failed: {type(error).__name__}: {error}")
        return None, [None] * len(expected)


def locate(texts, slots, edition, page, rotation, verdicts, reader, progress=print):
    """Locate one page, read it with OCR, and label its words (``words_settle``).

    Returns (its line of the word file, the reason for each slot's label)."""
    expected = slots.page_slots(edition, page)
    fields = ("bkid", "c", "v", "p", "letters", "maqaf")
    own = word_locator.Texts.page_units(texts, edition, page)
    if [[u[k] for k in fields] for u in own] != [
        [s[k] for k in fields] for s in expected
    ]:
        raise ValueError(f"{edition} {page}: the locator's atoms differ from the slots")
    found, model = word_locator.locate_page(texts, edition, page, rotation)
    if model["atoms"] != len(expected):
        raise ValueError(
            f"{edition} {page}: the locator aligned {model['atoms']} atoms"
        )
    height, width = model["gray"].shape
    cost = _cost(model)
    places, bands, seen = [], {}, Counter()
    for slot in expected:
        atom = slot["bkid"], slot["c"], slot["v"], slot["p"]
        seen[atom] += 1
        verdict = verdicts.get((edition, page, atom, seen[atom]), {})
        place = found.get((*atom[:3], atom[3] + (seen[atom] - 1) * REPEAT_STEP))
        own, doubt = None, cost
        if place is not None:
            x0, y0, x1, y1 = place["box"]
            # A box with no extent, as on the Simanim Tiqqun's C132.jpg, or not inside the
            # image, as on the Simanim Tanakh's C3-Ee-0923.jpg, is no place.
            if 0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height:
                own = [x0, y0, x1, y1]
                doubt = doubt or _doubts(place["flags"], model["flags"])
                if bands.setdefault(place["line"], (y0, y1)) != (y0, y1):
                    raise ValueError(f"{edition} {page}: two bands for one line")
        places.append(
            {
                "locator": own,
                "wrong": verdict.get("verdict") == "wrong",
                "judged_doubt": verdict.get("verdict") == "doubt",
                "doubt": doubt,
                "eye": verdict.get("box"),
                "letters": slot["letters"],
            }
        )
    ocr, counted = _read(
        reader, edition, model, expected, (width, height), progress, f"{edition} {page}"
    )
    for place, box in zip(places, counted):
        place["ocr"] = box
    line_bands = [[line, *bands[line]] for line in sorted(bands)]
    rows, whys = [], []
    for slot, (label, why, box, other) in zip(
        expected, words_settle.settle_page(places, ocr)
    ):
        line = None if box is None else words.line_of(box, line_bands)
        rows.append(_row(slot, label, line, box, other))
        whys.append(why)
    record = {
        "page": page,
        "size": [width, height],
        "rotation_clockwise": rotation,
        "column": list(model["column"]),
        "lines": model["lines"],
        "line_bands": line_bands,
        "slots": rows,
    }
    return record, whys


def _failed(slots, edition, page, rotation):
    """A page on which the locator failed: no word found."""
    rows = [
        _row(slot, words.NOT_FOUND, None, None, None)
        for slot in slots.page_slots(edition, page)
    ]
    record = {
        "page": page,
        "size": None,
        "rotation_clockwise": rotation,
        "column": None,
        "lines": None,
        "line_bands": None,
        "slots": rows,
    }
    return record, ["the locator failed"] * len(rows)


def _generated_by(reader):
    root = paths.repo_root()
    head = subprocess.run(
        git_command(root, "rev-parse", "HEAD"),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    ).stdout.strip()
    dirty = subprocess.run(
        git_command(root, "diff", "--quiet", "HEAD", "--", "py"), check=False
    ).returncode
    if dirty not in (0, 1):
        raise RuntimeError("git diff failed")
    return {
        "command": COMMAND,
        "commit": head,
        "uncommitted_changes": dirty == 1,
        "ocr": reader.provenance(),
    }


def _tally(page):
    return Counter(row[4] for row in page["slots"])


def _counts(tally):
    return ", ".join(f"{tally[label]} {label}" for label in words.LABELS)


def run(edition, pages=None, progress=print):
    """Locate every page of ``edition`` that has a page record, or only ``pages``, and
    write its word file, keeping the other pages' lines when ``pages`` are named.

    Returns the number of pages on which the locator failed; on each, no word is found.
    At the end it prints how many slots got each label for each reason.
    """
    slots = words.Slots()
    known = slots.pages(edition)
    if pages:
        unknown = sorted(set(pages) - set(known))
        if unknown:
            raise ValueError(f"{edition}: no page record for {unknown}")
        todo = [name for name in known if name in set(pages)]
        old = {}
        if words.word_file_path(edition).exists():
            old = {page["page"]: page for page in words.read_word_file(edition)[1]}
    else:
        todo, old = list(known), {}
    verdicts = words.read_verdicts()
    texts = _SlotTexts()
    reader = words_ocr.Reader()
    generated_by = _generated_by(reader)
    done, totals, reasons, errors, t0 = {}, Counter(), Counter(), 0, time.perf_counter()

    def save():
        merged = old | done
        words.write_word_file(
            edition,
            words.header(edition, generated_by),
            [merged[name] for name in known if name in merged],
        )

    for n, name in enumerate(todo, 1):
        start = time.perf_counter()
        try:
            done[name], whys = locate(
                texts, slots, edition, name, known[name], verdicts, reader, progress
            )
        except Exception as error:  # pylint: disable=broad-exception-caught
            errors += 1
            done[name], whys = _failed(slots, edition, name, known[name])
            progress(
                f"{edition} {name}: the locator failed: {type(error).__name__}: {error}"
            )
        tally = _tally(done[name])
        totals += tally
        reasons += Counter(zip((row[4] for row in done[name]["slots"]), whys))
        progress(
            f"{n}/{len(todo)} {name}: {_counts(tally)},"
            f" {time.perf_counter() - start:.1f} s"
        )
        if n % SAVE_EVERY == 0:
            save()
    save()
    reader.close()
    progress(
        f"{edition}: {len(todo)} pages located in {time.perf_counter() - t0:.0f} s;"
        f" {_counts(totals)}; {errors} pages failed"
    )
    for (label, why), count in sorted(reasons.items(), key=lambda kv: -kv[1]):
        progress(f"  {count:7} {label}: {why}")
    return errors
