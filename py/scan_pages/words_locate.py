"""Write the word index's files with the word locator: ``main_scan_pages.py words``.

doc/scan-pages.md, "Word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun",
5.2, is the design. ``sd_editions.word_locator.locate_page`` runs unchanged on every page
that has a page record, or on the pages named, and its boxes, lines and flags are written
as ``scan_pages.words`` defines them. Then OCR checks the page's boxes (``words_ocr``, 5.7;
Ben's 296-8 A of 2026-12-18), adding its codes and its own boxes where the two disagree. It
reads the scans, ``in/scan-pages/``, ``in/tessdata/`` and MAM-parsed, and never MAM-private.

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
from sd_editions import word_locator

COMMAND = "py/main_scan_pages.py words"
# Where the page index puts an atom on a page twice, the second slot's atom number is raised
# by this much for the locator, and the third's by twice this (``_SlotTexts``).
REPEAT_STEP = 10_000
# How often a run writes the pages it has located so far.
SAVE_EVERY = 100
_COST_FLAG = "its page's alignment cost per atom is "
_LOCATOR_FLAGS = {
    "its line has unmatched ink or an unplaced atom": words.LINE,
    "merged with a neighbour that no maqaf joins": words.MERGED,
}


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


def _codes(flags, page_flags):
    """The slot codes for the locator's flags on a word, the page's own flag left out."""
    codes = []
    for flag in flags:
        if flag in page_flags:
            continue
        if flag.startswith("width ") and flag.endswith(" of the prediction"):
            codes.append(words.WIDTH)
        elif flag in _LOCATOR_FLAGS:
            codes.append(_LOCATOR_FLAGS[flag])
        else:
            raise ValueError(f"unknown word locator flag {flag!r}")
    return codes


def _page_codes(model):
    if any(not flag.startswith(_COST_FLAG) for flag in model["flags"]):
        raise ValueError(f"unknown word locator page flag in {model['flags']!r}")
    return [words.COST] if model["flags"] else []


def _row(slot, line, box, codes, verdicts, key):
    codes = list(codes)
    if slot["kq"]:
        codes.append(words.KQ)
    if key in verdicts:
        codes.append(verdicts[key])
    return [slot["bkid"], slot["c"], slot["v"], slot["p"], line, *box, codes]


def _check_with_ocr(reader, edition, model, expected, rows, page_flags):
    """Add OCR's codes to a located page's rows and flags; return its ocr_boxes.

    A slot whose boxes disagree (``words_ocr.compare``) gets 'ocr' after the locator's
    codes, and OCR's box, clipped to the image, goes in ocr_boxes.
    """
    height, width = model["gray"].shape
    ocr = reader.read_page(model["gray"], model["column"], edition)
    placed = words_ocr.align(ocr, expected, edition)
    disagree, missed = words_ocr.compare(ocr, placed, rows, edition)
    ocr_boxes = []
    for k, (x0, y0, x1, y1) in disagree:
        box = [max(0, x0), max(0, y0), min(width, x1), min(height, y1)]
        if not (box[0] < box[2] and box[1] < box[3]):
            continue
        codes = rows[k][9]
        after = [c for c in codes if c in (words.KQ, words.DEGENERATE)]
        after += [c for c in codes if c.startswith("verdict-")]
        rows[k][9] = [c for c in codes if c not in after] + [words.OCR] + after
        ocr_boxes.append([k, *box])
    if missed:
        page_flags.append(words.OCR_LINE)
    return ocr_boxes


def locate(texts, slots, edition, page, rotation, verdicts, reader, progress=print):
    """Locate one page and check it with OCR; return its line of the word file."""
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
    page_flags = _page_codes(model)
    rows, seen = [], Counter()
    for slot in expected:
        atom = slot["bkid"], slot["c"], slot["v"], slot["p"]
        seen[atom] += 1
        key = edition, page, atom, seen[atom]
        place = found.get((*atom[:3], atom[3] + (seen[atom] - 1) * REPEAT_STEP))
        if place is None:
            rows.append(_row(slot, None, [None] * 4, [], verdicts, key))
            continue
        x0, y0, x1, y1 = place["box"]
        if not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
            # No extent, as on the Simanim Tiqqun's C132.jpg, or not inside the image, as
            # on the Simanim Tanakh's C3-Ee-0923.jpg.
            rows.append(_row(slot, None, [None] * 4, [words.DEGENERATE], verdicts, key))
            continue
        codes = _codes(place["flags"], model["flags"])
        rows.append(_row(slot, place["line"], [x0, y0, x1, y1], codes, verdicts, key))
    try:
        ocr_boxes = _check_with_ocr(reader, edition, model, expected, rows, page_flags)
    except Exception as error:  # pylint: disable=broad-exception-caught
        # The locator's boxes stand; the page says that OCR did not check them.
        for row in rows:
            row[9] = [c for c in row[9] if c != words.OCR]
        page_flags = [*_page_codes(model), words.OCR_ERROR]
        ocr_boxes = []
        progress(f"{edition} {page}: OCR failed: {type(error).__name__}: {error}")
    return {
        "page": page,
        "size": [width, height],
        "rotation_clockwise": rotation,
        "column": list(model["column"]),
        "lines": model["lines"],
        "page_flags": page_flags,
        "ocr_boxes": ocr_boxes,
        "slots": rows,
    }


def _failed(slots, edition, page, rotation, verdicts):
    """A page on which the locator failed: every slot unplaced, and the page flagged."""
    rows, seen = [], Counter()
    for slot in slots.page_slots(edition, page):
        atom = slot["bkid"], slot["c"], slot["v"], slot["p"]
        seen[atom] += 1
        key = edition, page, atom, seen[atom]
        rows.append(_row(slot, None, [None] * 4, [], verdicts, key))
    return {
        "page": page,
        "size": None,
        "rotation_clockwise": rotation,
        "column": None,
        "lines": None,
        "page_flags": [words.ERROR],
        "ocr_boxes": [],
        "slots": rows,
    }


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
    rows = page["slots"]
    return Counter(
        slots=len(rows),
        unplaced=sum(row[4] is None for row in rows),
        doubtful=sum(
            row[4] is not None and words.doubtful(row[9], page["page_flags"])
            for row in rows
        ),
        ocr=sum(words.OCR in row[9] for row in rows),
    )


def run(edition, pages=None, progress=print):
    """Locate every page of ``edition`` that has a page record, or only ``pages``, and
    write its word file, keeping the other pages' lines when ``pages`` are named.

    Returns the number of pages on which the locator failed; each is written with the page
    flag 'error'.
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
    done, totals, errors, t0 = {}, Counter(), 0, time.perf_counter()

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
            done[name] = locate(
                texts, slots, edition, name, known[name], verdicts, reader, progress
            )
        except Exception as error:  # pylint: disable=broad-exception-caught
            errors += 1
            done[name] = _failed(slots, edition, name, known[name], verdicts)
            progress(
                f"{edition} {name}: the locator failed: {type(error).__name__}: {error}"
            )
        tally = _tally(done[name])
        totals += tally
        progress(
            f"{n}/{len(todo)} {name}: {tally['slots']} slots, {tally['unplaced']}"
            f" unplaced, {tally['doubtful']} doubtful, {tally['ocr']} with 'ocr',"
            f" {time.perf_counter() - start:.1f} s"
        )
        if n % SAVE_EVERY == 0:
            save()
    save()
    reader.close()
    progress(
        f"{edition}: {len(todo)} pages located in {time.perf_counter() - t0:.0f} s;"
        f" {totals['slots']} slots, {totals['unplaced']} unplaced,"
        f" {totals['doubtful']} doubtful, {totals['ocr']} with 'ocr';"
        f" {errors} pages failed"
    )
    return errors
