"""The word index of Koren, the Simanim Tanakh and the Simanim Tiqqun: files, slots, lint.

doc/scan-pages.md, "Word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun",
is the plan and the record. For each of the three editions, ``in/scan-pages/words/<edition
id>.jsonl`` gives, for every atom slot on every text page that has a page record, its line
on the page and its box in the scan's pixels, or says that the word locator could not place
it. Line 1 is the header; each later line is one page, in the page index's ``pages`` order,
so a regenerated page shows in Git as one changed line.

``words_locate`` writes the files with the word locator (``main_scan_pages.py words``). This
module says which slots a page has, reads the files and lints them. It reads only the tracked
files, the tracked page index and MAM-parsed, so its lint runs in any clone.

A page's slots are the atoms that the page index puts on it, in the order of the text, as
the locator takes them (``sd_editions.word_locator.Texts.page_units``): on a page where one
book ends and another begins, the continuing book first; in the Simanim Tiqqun, each
occurrence interval on the page in the index's order, so an atom that the page has twice
has two slots. ``words_locate`` checks, page by page, that the locator's atoms are these.
"""

import json
from collections import Counter

from mb_cmn import bib_locales
from mb_cmn import paths
from mb_cmn import public_data_consumer_notice as notice
from mb_cmn import read_books_from_mam_parsed_plus as plus
from scan_pages import editions
from scan_pages import index_io
from scan_pages import text

WORD_EDITIONS = (editions.KOREN, editions.SIMANIM_TANAKH, editions.SIMANIM_TIQQUN)

# A slot's flag codes. The first three are the word locator's own flags; 'ocr' is the
# second pass's (``words_ocr``; Ben's 296-8 A of 2026-12-18).
WIDTH = "width"
LINE = "line"
MERGED = "merged"
OCR = "ocr"
KQ = "kq"
DEGENERATE = "degenerate"
VERDICT_WRONG = "verdict-wrong"
VERDICT_DOUBT = "verdict-doubt"
SLOT_FLAGS = (WIDTH, LINE, MERGED, OCR, KQ, DEGENERATE, VERDICT_WRONG, VERDICT_DOUBT)
VERDICT_CODES = {"wrong": VERDICT_WRONG, "doubt": VERDICT_DOUBT}
# A page's flag codes. 'cost' and 'error' apply to every slot on the page.
COST = "cost"
ERROR = "error"
OCR_LINE = "ocr-line"
OCR_ERROR = "ocr-error"
PAGE_FLAGS = (COST, ERROR, OCR_LINE, OCR_ERROR)
# A box is doubtful where its slot or its page has one of these codes (Ben's 296-2 A of
# 2026-12-17, in doc/scan-pages.md, 5.1): the word is on or near the slot's line, within
# NEAR_LINES lines, and the box is only a hint, never a find. The locator's own three slot
# codes and its page cost code are 296-2 A's; 'ocr' is 296-8 A's, and where a slot has it
# the word may instead be at OCR's box, in the page's ocr_boxes; a box judged wrong or
# doubtful on the scan is no find either. 'kq' says what the slot is, not that its box is
# in doubt.
DOUBT_FLAGS = (WIDTH, LINE, MERGED, OCR, VERDICT_WRONG, VERDICT_DOUBT)
DOUBT_PAGE_FLAGS = (COST,)
NEAR_LINES = 2
# What generated_by records of the OCR (``words_ocr.Reader.provenance``).
OCR_PROVENANCE_KEYS = {"engine", "binding", "model", "model_sha256"}


def doubtful(flags, page_flags):
    """Whether a placed box with these slot and page codes is doubtful."""
    return bool(
        set(flags) & set(DOUBT_FLAGS) or set(page_flags) & set(DOUBT_PAGE_FLAGS)
    )


PAGE_KEYS = (
    "page",
    "size",
    "rotation_clockwise",
    "column",
    "lines",
    "page_flags",
    "ocr_boxes",
)
COLUMN_DICTIONARY = {
    "generated_by": (
        "the command that writes this file, MAM-basics' commit at its last run, which"
        " may have rerun only some pages, and the OCR engine, its Python binding and its"
        " model, with the model's SHA-256 (object)"
    ),
    "page": "the scan's file name, as in the page index (str)",
    "size": (
        "[width, height] in pixels of the image the boxes are in: the stored JPEG"
        " turned clockwise by rotation_clockwise (ints; null on a page with 'error')"
    ),
    "rotation_clockwise": (
        "the degrees by which the stored JPEG is turned clockwise before its boxes"
        " apply, as the page index records them: 0 or 90 (int)"
    ),
    "column": (
        "[x0, x1], the text column the locator read; in the Simanim Tiqqun, its"
        " pointed column (ints; null on a page with 'error')"
    ),
    "lines": (
        "the number of lines of text the locator found on the page, running heads"
        " included (int; null on a page with 'error')"
    ),
    "page_flags": (
        "the page's codes: 'cost', the locator's alignment cost per atom is at least"
        " five times its edition's typical cost, as on a page scanned upside down, so"
        " every box on the page is doubtful (see flags); 'error', the locator failed on"
        " the page, and every slot is unplaced; 'ocr-line', OCR placed atoms, as 'ocr'"
        " counts them (see flags), on a line of the page on which the locator drew no box; 'ocr-error', OCR failed on the"
        " page, so no slot was checked by OCR (list of str)"
    ),
    "ocr_boxes": (
        "for each slot with the code 'ocr', in the order of the slots, [k, x0, y0, x1,"
        " y1]: k counts the page's slots from 0, and the box is where OCR, reading the"
        " line by itself, put the slot's atom, from the ink of the letters it aligned"
        " with the atom's, as tall as the band OCR read (list)"
    ),
    "slots": (
        "every atom slot that the page index puts on the page, in the order of the"
        " text, each [bkid, chapter, verse, atom, line, x0, y0, x1, y1, flags]. The"
        " atom counts from 1 within the verse, as in the page index; the line counts"
        " from 1 at the top of the page, running heads included; the box's corners are"
        " in pixels, and every box on one line has the same y0 and y1. The line and the"
        " box are null for a slot the locator did not place (list)"
    ),
    "flags": (
        "a slot's codes: 'width', the box's width is outside 0.8 to 1.25 of the width"
        " predicted from MAM's letters; 'line', its line has ink the locator left"
        " unmatched or an atom it left unplaced; 'merged', its box was split from ink"
        " shared with a neighbour that no maqaf joins to it; 'ocr', OCR put the atom"
        " elsewhere, with at least two of its letters, and half of them, exactly as MAM"
        " has them: the centre of OCR's box (ocr_boxes) lies outside the locator's box,"
        " or the locator left the slot unplaced (OCR does not check the Simanim Tanakh's"
        " slots with 'kq'); 'kq', the slot is drawn from a"
        " ketiv/qere of any kind; 'degenerate', the locator gave the slot a box with no"
        " width or no height, or not inside the image, so it is written as unplaced;"
        " 'verdict-wrong' and 'verdict-doubt', the box was looked at on the scan and"
        " judged wrong or doubtful (in/scan-pages/words/box-verdicts.json). A box is"
        " doubtful where its slot has 'width', 'line', 'merged', 'ocr', 'verdict-wrong'"
        " or 'verdict-doubt', or its page has 'cost': the word is on the slot's line or"
        " within two lines of it, or, where the slot has 'ocr', at OCR's box, and the"
        " box is only a hint, which no check takes as the word's place (list of str)"
    ),
}
_DESCRIPTION = (
    "Word index of the {title}: for every atom slot of MAM's text that the page index"
    " (in/scan-pages/{edition}.json) puts on a text page, the line and the box where"
    " MAM-basics' word locator placed it on the scan. Line 1 is this header; each later"
    " line is one page, in the page index's order of pages."
)


def words_dir():
    """The tracked folder of the word index."""
    return editions.index_dir() / "words"


def word_file_path(edition):
    """An edition's tracked word file."""
    if edition not in WORD_EDITIONS:
        raise ValueError(f"no word index for {edition!r}")
    return words_dir() / f"{edition}.jsonl"


def verdicts_path():
    """The tracked list of box verdicts (plan 5.5)."""
    return words_dir() / "box-verdicts.json"


def header(edition, generated_by):
    """The header, line 1 of an edition's word file."""
    title = editions.TITLES[edition]
    return {
        "edition": edition,
        "description": _DESCRIPTION.format(title=title, edition=edition),
        "consumer_notice": notice.word_index_notice(title),
        "generated_by": generated_by,
        "column_dictionary": COLUMN_DICTIONARY,
    }


def read_word_file(edition):
    """Return (header, pages) from an edition's word file."""
    lines = word_file_path(edition).read_text(encoding="utf-8").split("\n")
    if lines[-1] != "" or not lines[0]:
        raise ValueError(
            f"{edition}: a word file ends with one newline after its header"
        )
    values = [json.loads(line) for line in lines[:-1]]
    return values[0], values[1:]


def write_word_file(edition, head, pages):
    """Write an edition's word file: the header, then one line per page, LF endings."""
    path = word_file_path(edition)
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = [
        json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        for value in (head, *pages)
    ]
    path.write_bytes(("\n".join(rows) + "\n").encode("utf-8"))


def read_verdicts():
    """Return the box verdicts: {(edition, page, (bkid, c, v, atom), repeat): code}.

    ``repeat`` is 1, or 2 for the second slot of an atom that a page has twice. Each entry
    is ``{edition, page, slot, verdict, note}``, with ``repeat`` only where it is not 1.
    """
    data = json.loads(verdicts_path().read_text(encoding="utf-8"))
    if set(data) != {"description", "verdicts"} or not isinstance(
        data["verdicts"], list
    ):
        raise ValueError("box-verdicts.json has a description and a list of verdicts")
    codes = {}
    for entry in data["verdicts"]:
        keys = {"edition", "page", "slot", "verdict", "note"}
        repeat = entry.get("repeat", 1)
        if (
            not keys <= set(entry) <= keys | {"repeat"}
            or entry["edition"] not in WORD_EDITIONS
            or entry["verdict"] not in VERDICT_CODES
            or not isinstance(entry["note"], str)
            or not entry["note"].strip()
            or type(repeat) is not int
            or repeat < 1
            or ("repeat" in entry and repeat == 1)
            or len(entry["slot"]) != 4
            or entry["slot"][0] not in bib_locales.ALL_BK39_IDS
            or any(type(n) is not int or n < 1 for n in entry["slot"][1:])
        ):
            raise ValueError(f"invalid box verdict: {entry}")
        key = entry["edition"], entry["page"], tuple(entry["slot"]), repeat
        if key in codes:
            raise ValueError(f"two box verdicts for one slot: {entry}")
        codes[key] = VERDICT_CODES[entry["verdict"]]
    return codes


class Slots:
    """Each page's slots in the three editions, from the page index and MAM-parsed."""

    def __init__(self, books=None):
        self._books = books
        self._indexes = {}
        self._flat = {}

    def index(self, edition):
        if edition not in self._indexes:
            self._indexes[edition] = index_io.read_index(edition)
        return self._indexes[edition]

    def _book(self, bkid):
        """The book's slots in the order of the text, and each atom's place among them."""
        if bkid not in self._flat:
            books = self._books
            if books is None:
                books = plus.read_parsed_plus_bk39s(
                    [bkid], mam_parsed_path=paths.mam_parsed_path()
                )
            links = text.book_atom_links(bkid, books)
            kq = text.book_atom_kq(bkid, books)
            flat, ordinal = [], {}
            for (c, v), pairs in links.items():
                for p, ((letters, maqaf), drawn) in enumerate(zip(pairs, kq[c, v]), 1):
                    ordinal[c, v, p] = len(flat)
                    flat.append(
                        {
                            "bkid": bkid,
                            "c": c,
                            "v": v,
                            "p": p,
                            "letters": letters,
                            "maqaf": maqaf,
                            "kq": drawn,
                        }
                    )
            self._flat[bkid] = flat, ordinal
        return self._flat[bkid]

    def pages(self, edition):
        """{page: rotation_clockwise} for every page with a page record, in index order.

        In the Simanim Tiqqun, a page with an occurrence interval; its rotation is the
        interval's, the same for every interval on the page.
        """
        index = self.index(edition)
        rotations = {}
        if edition == editions.SIMANIM_TIQQUN:
            for occurrence in index["tiqqun"]["occurrences"]:
                for leaf in occurrence["pages"]:
                    turn = leaf.get("rotation_clockwise", 0)
                    if rotations.setdefault(leaf["page"], turn) != turn:
                        raise ValueError(f"{leaf['page']}: two rotations")
        elif edition in WORD_EDITIONS:
            for rec in index["recs"]:
                if rec["stopc"] is None:
                    raise ValueError(f"{edition} {rec['page']}: an unread page record")
                rotations[rec["page"]] = 0
        else:
            raise ValueError(f"no word index for {edition!r}")
        return {
            row["file"]: rotations[row["file"]]
            for row in index["pages"]
            if row["file"] in rotations
        }

    def page_spans(self, edition, page):
        """The (bkid, start, stop) spans that the index puts on a page, in the order of the
        text: ``sd_editions.word_locator.Texts.page_spans``'s order."""
        index = self.index(edition)
        if edition == editions.SIMANIM_TIQQUN:
            return [
                (occ["bkid"], tuple(leaf["start"]), tuple(leaf["stop"]))
                for occ in index["tiqqun"]["occurrences"]
                for leaf in occ["pages"]
                if leaf["page"] == page
            ]
        spans = [
            (
                rec["bkid"],
                (rec["startc"], rec["startv"], rec["startp"]),
                (rec["stopc"], rec["stopv"], rec["stopp"]),
            )
            for rec in index["recs"]
            if rec["page"] == page
        ]
        # A book that continues from the page before comes first, then the books that
        # begin here, in the canonical order of the books.
        return sorted(
            spans,
            key=lambda s: (s[1] == (1, 1, 1), bib_locales.ALL_BK39_IDS.index(s[0])),
        )

    def page_slots(self, edition, page):
        """The page's slots, in the order of the text, each a dict with bkid, c, v, p,
        letters, maqaf (whether a maqaf joins it to the next atom) and kq."""
        slots = []
        for bkid, start, stop in self.page_spans(edition, page):
            flat, ordinal = self._book(bkid)
            slots += flat[ordinal[start] : ordinal[stop] + 1]
        if not slots:
            raise ValueError(f"{edition} {page}: the index puts no atoms on this page")
        return slots


def _check_ocr(where, page, rows, problems):
    """Lint a page's OCR codes and ocr_boxes against its slots."""
    flags = page["page_flags"]
    ocr_rows = page["ocr_boxes"]
    flagged = [
        k
        for k, row in enumerate(rows)
        if len(row) == 10 and isinstance(row[9], list) and OCR in row[9]
    ]
    unchecked = ERROR in flags or OCR_ERROR in flags
    if (
        not isinstance(ocr_rows, list)
        or any(not isinstance(r, list) or len(r) != 5 for r in ocr_rows)
        or [r[0] for r in ocr_rows] != flagged
        or (unchecked and (flagged or OCR_LINE in flags))
        or (ERROR in flags and OCR_ERROR in flags)
    ):
        problems.append(f"{where}: ocr_boxes or OCR codes do not match the slots")
        return
    if ocr_rows:
        width, height = page["size"]
        for _, x0, y0, x1, y1 in ocr_rows:
            if not all(type(n) is int for n in (x0, y0, x1, y1)) or not (
                0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height
            ):
                problems.append(
                    f"{where}: OCR box {[x0, y0, x1, y1]} outside the image"
                )


def _check_page(edition, page, expected, rotation, verdicts, problems):
    """Lint one page's line; return (slots, unplaced, verdict keys found)."""
    where = f"{edition} {page['page']}"
    # A page line written before the OCR pass (Ben's 296-8 A) has no ocr_boxes and no OCR
    # code; the editions are regenerated one at a time.
    checked_by_ocr = "ocr_boxes" in page
    keys = set(PAGE_KEYS) if checked_by_ocr else set(PAGE_KEYS) - {"ocr_boxes"}
    if set(page) != {*keys, "slots"}:
        problems.append(f"{where}: keys {sorted(page)}")
        return 0, 0, set()
    flags = page["page_flags"]
    failed = ERROR in flags
    if (
        page["rotation_clockwise"] != rotation
        or not isinstance(flags, list)
        or not set(flags) <= set(PAGE_FLAGS)
        or len(set(flags)) != len(flags)
        or (failed and any(page[k] is not None for k in ("size", "column", "lines")))
        or (not checked_by_ocr and set(flags) & {OCR_LINE, OCR_ERROR})
    ):
        problems.append(f"{where}: bad rotation, page flags or error record")
        return 0, 0, set()
    rows = page["slots"]
    if [row[:4] for row in rows] != [
        [s["bkid"], s["c"], s["v"], s["p"]] for s in expected
    ]:
        problems.append(f"{where}: its slots are not the page index's, in order")
        return len(rows), 0, set()
    if checked_by_ocr:
        _check_ocr(where, page, rows, problems)
    elif any(len(row) == 10 and OCR in row[9] for row in rows):
        problems.append(f"{where}: a slot has 'ocr' on a page with no ocr_boxes")
    if not failed:
        (width, height), (left, right), lines = (
            page["size"],
            page["column"],
            page["lines"],
        )
    unplaced, last_line, line_rows, found, repeats = 0, 0, {}, set(), Counter()
    for row, slot in zip(rows, expected):
        atom = tuple(row[:4])
        repeats[atom] += 1
        line, box, codes = row[4], row[5:9], row[9]
        say = f"{where} {' '.join(map(str, atom))}"
        if (
            len(row) != 10
            or not isinstance(codes, list)
            or not set(codes) <= set(SLOT_FLAGS)
            or len(set(codes)) != len(codes)
        ):
            problems.append(f"{say}: malformed slot {row}")
            continue
        if (KQ in codes) != slot["kq"]:
            problems.append(f"{say}: 'kq' differs from the slot's ketiv/qere flag")
        key = edition, page["page"], atom, repeats[atom]
        verdict = verdicts.get(key)
        if verdict is not None:
            found.add(key)
        if {c for c in codes if c.startswith("verdict-")} != (
            {verdict} if verdict else set()
        ):
            problems.append(f"{say}: verdict codes differ from box-verdicts.json")
        if line is None:
            unplaced += 1
            if any(n is not None for n in box) or {WIDTH, LINE, MERGED} & set(codes):
                problems.append(f"{say}: an unplaced slot has a box or a locator flag")
            continue
        x0, y0, x1, y1 = box
        if failed or DEGENERATE in codes:
            problems.append(f"{say}: a placed slot on a failed page or with no extent")
        elif not all(type(n) is int for n in (line, *box)):
            problems.append(f"{say}: line and box are integers")
        elif not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
            problems.append(f"{say}: box {box} outside the image {width}x{height}")
        elif not left <= x0 < x1 <= right:
            problems.append(f"{say}: box {box} outside the column {left}-{right}")
        elif not last_line <= line <= lines:
            problems.append(f"{say}: line {line} after line {last_line} of {lines}")
        elif line_rows.setdefault(line, (y0, y1)) != (y0, y1):
            problems.append(f"{say}: its y0 and y1 differ from its line's")
        else:
            last_line = line
    return len(rows), unplaced, found


def check_word_files(books, problems):
    """Lint the three editions' word files and the verdict list; return their counts.

    Every page line names a page that has a page record, once, in the page index's order;
    its slots are the page index's (``Slots.page_slots``), in order; each placed box lies in
    the image and in the page's column, every box on a line has that line's y0 and y1, and
    lines never decrease along the slots; 'kq' marks exactly the slots drawn from a
    ketiv/qere; and the verdict codes are exactly box-verdicts.json's, each of whose
    entries names a slot that exists.
    """
    slots = Slots(books)
    try:
        verdicts = read_verdicts()
    except (OSError, ValueError, KeyError, TypeError) as error:
        problems.append(f"box-verdicts.json: {error}")
        verdicts = {}
    counts, found = {}, set()
    for edition in WORD_EDITIONS:
        try:
            head, pages = read_word_file(edition)
        except (OSError, ValueError) as error:
            problems.append(f"{edition}: word file: {error}")
            continue
        generated = head.get("generated_by")
        if head != header(edition, generated) or not (
            isinstance(generated, dict)
            and set(generated) == {"command", "commit", "uncommitted_changes", "ocr"}
            and isinstance(generated["ocr"], dict)
            and set(generated["ocr"]) == OCR_PROVENANCE_KEYS
        ):
            problems.append(
                f"{edition}: the word file's header is not the canonical one"
            )
        known = slots.pages(edition)
        names = [page.get("page") for page in pages]
        if len(set(names)) != len(names) or names != [n for n in known if n in names]:
            problems.append(
                f"{edition}: word file pages are unknown, repeated or out of order"
            )
            continue
        totals = Counter(pages=len(pages), recorded=len(known))
        for page in pages:
            n, unplaced, keys = _check_page(
                edition,
                page,
                slots.page_slots(edition, page["page"]),
                known[page["page"]],
                verdicts,
                problems,
            )
            totals["slots"] += n
            totals["unplaced"] += unplaced
            found |= keys
        counts[edition] = dict(totals)
    for key in sorted(set(verdicts) - found):
        problems.append(f"box-verdicts.json: {key} names no slot in a word file")
    return counts
