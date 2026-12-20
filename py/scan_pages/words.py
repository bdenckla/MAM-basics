"""The word index of Koren, the Simanim Tanakh and the Simanim Tiqqun: files, slots, lint.

doc/scan-pages.md, "Word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun",
is the plan and the record. For each of the three editions, ``in/scan-pages/words/<edition
id>.jsonl`` gives, for every atom slot on every text page that has a page record, its line
on the page, its box in the scan's pixels and one label, how sure that place is (Ben's 313-5
A of 2026-12-20). Line 1 is the header; each later line is one page, in the page index's
``pages`` order, so a regenerated page shows in Git as one changed line.

``words_locate`` writes the files with the word locator and OCR (``main_scan_pages.py
words``), and ``words_settle`` gives the labels. This module says which slots a page has,
reads the files and lints them. It reads only the tracked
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

# A slot's label (Ben's 313-5 A of 2026-12-20, in doc/scan-pages.md, 5.8): how sure the
# index is of the word's place, the only thing it keeps of how the place was found.
SURE = "sure"
LIKELY = "likely"
UNSURE = "unsure"
NOT_FOUND = "not found"
LABELS = (SURE, LIKELY, UNSURE, NOT_FOUND)
# What box-verdicts.json may say of a box of the locator's (5.5).
VERDICTS = ("wrong", "doubt")
# An unsure word may be on its place's line or within this many lines of it, so its crop
# shows them (Ben's 296-2 A of 2026-12-17).
NEAR_LINES = 2
# What generated_by records of the OCR (``words_ocr.Reader.provenance``).
OCR_PROVENANCE_KEYS = {"engine", "binding", "model", "model_sha256"}


def line_of(box, line_bands):
    """The line of a box: the line whose band (a page's ``line_bands``) holds the box's
    centre, else the line of the nearest band; None on a page with no band."""
    if not line_bands:
        return None
    y = (box[1] + box[3]) / 2

    def gap(band):
        _, y0, y1 = band
        return 0 if y0 <= y <= y1 else min(abs(y - y0), abs(y - y1))

    return min(line_bands, key=gap)[0]


PAGE_KEYS = (
    "page",
    "size",
    "rotation_clockwise",
    "column",
    "lines",
    "line_bands",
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
        " turned clockwise by rotation_clockwise (ints; null on a page that the locator"
        " could not read, where every slot is not found)"
    ),
    "rotation_clockwise": (
        "the degrees by which the stored JPEG is turned clockwise before its boxes"
        " apply, as the page index records them: 0 or 90 (int)"
    ),
    "column": (
        "[x0, x1], the text column the locator read; in the Simanim Tiqqun, its"
        " pointed column (ints; null where size is)"
    ),
    "lines": (
        "the number of lines of text the locator found on the page, running heads"
        " included (int; null where size is)"
    ),
    "line_bands": (
        "for each line on which the locator drew a box, in order, [line, y0, y1], the"
        " band its boxes on that line share; a crop of a line shows its band (list;"
        " null where size is)"
    ),
    "slots": (
        "every atom slot that the page index puts on the page, in the order of the"
        " text, each [bkid, chapter, verse, atom, label, line, box, other, kq]. The"
        " atom counts from 1 within the verse, as in the page index. label: see label."
        " box: [x0, y0, x1, y1] in pixels, the word's box where label is sure or"
        " likely, and one place where it may be where label is unsure; null where label"
        " is not found. other: where label is unsure, a second place where the word may"
        " be, else null. line: the line of box, whose band in line_bands holds the"
        " box's centre, or else the nearest band's; lines count from 1 at the top of the"
        " page, running heads included; null with no box. kq: true where the slot is"
        " drawn from a ketiv/qere of any kind (list)"
    ),
    "label": (
        "how sure the index is of the word's place: 'sure', the word locator and OCR,"
        " two independent ways of finding a word, put it in the same place, or the box"
        " was drawn on the scan by eye (in/scan-pages/words/box-verdicts.json); 'likely',"
        " one place stands and nothing contradicts it; 'unsure', there are two places"
        " and nothing chooses between them, or one place that nothing confirms, and the"
        " word may be at either, on their lines or within two lines of them, or"
        " elsewhere: neither box is its place; 'not found', neither way placed it, or its"
        " one box was judged wrong on the scan (str)"
    ),
}
_DESCRIPTION = (
    "Word index of the {title}: for every atom slot of MAM's text that the page index"
    " (in/scan-pages/{edition}.json) puts on a text page, the line and the box of its"
    " word on the scan, as MAM-basics' word locator and OCR found it, and how sure that"
    " place is. Line 1 is this header; each later line is one page, in the page index's"
    " order of pages."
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
    """Return the box verdicts: {(edition, page, (bkid, c, v, atom), repeat): {"verdict",
    "box"}}.

    ``repeat`` is 1, or 2 for the second slot of an atom that a page has twice. Each entry
    is ``{edition, page, slot, verdict, note}``, with ``repeat`` only where it is not 1, and
    ``box``, [x0, y0, x1, y1], where the word's box was drawn on the scan (Ben's 313-3 A and
    313-4 A of 2026-12-20); the value's ``box`` is None elsewhere.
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
        box = entry.get("box")
        if (
            not keys <= set(entry) <= keys | {"repeat", "box"}
            or entry["edition"] not in WORD_EDITIONS
            or entry["verdict"] not in VERDICTS
            or (
                "box" in entry
                and not (
                    isinstance(box, list)
                    and len(box) == 4
                    and all(type(n) is int for n in box)
                    and 0 <= box[0] < box[2]
                    and 0 <= box[1] < box[3]
                )
            )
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
        codes[key] = {"verdict": entry["verdict"], "box": box}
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


def _box_ok(box, size):
    """Whether ``box`` is [x0, y0, x1, y1], integers, with extent, inside the image."""
    width, height = size
    return (
        isinstance(box, list)
        and len(box) == 4
        and all(type(n) is int for n in box)
        and 0 <= box[0] < box[2] <= width
        and 0 <= box[1] < box[3] <= height
    )


def _bands_ok(page):
    """Whether a read page's line_bands are [line, y0, y1], integers, in order of line and
    of height, within the page's lines and its image."""
    bands, lines, (_, height) = page["line_bands"], page["lines"], page["size"]
    if not isinstance(bands, list) or type(lines) is not int:
        return False
    last_line, last_y = 0, -1
    for band in bands:
        if not (
            isinstance(band, list)
            and len(band) == 3
            and all(type(n) is int for n in band)
            and last_line < band[0] <= lines
            and last_y < band[1] < band[2] <= height
        ):
            return False
        last_line, last_y = band[0], band[1]
    return True


def _check_slot(say, row, slot, page, verdict, problems):
    """Lint one slot; return its label, or None where the slot is malformed."""
    if len(row) != 9 or row[4] not in LABELS or not isinstance(row[8], bool):
        problems.append(f"{say}: malformed slot {row}")
        return None
    label, line, box, other, kq = row[4:]
    if kq != slot["kq"]:
        problems.append(f"{say}: kq differs from the slot's ketiv/qere flag")
    if verdict is not None and verdict["box"] is not None:
        if label != SURE or box != verdict["box"]:
            problems.append(f"{say}: not sure at the box drawn by eye")
    if label == NOT_FOUND:
        if (line, box, other) != (None, None, None):
            problems.append(f"{say}: a word not found has a line or a box")
    elif page["size"] is None:
        problems.append(f"{say}: a word found on a page the locator could not read")
    elif not _box_ok(box, page["size"]):
        problems.append(f"{say}: box {box} is not a box inside the image")
    elif other is not None and (label != UNSURE or not _box_ok(other, page["size"])):
        problems.append(f"{say}: other {other} is not a second place of an unsure word")
    elif line != line_of(box, page["line_bands"]):
        problems.append(f"{say}: line {line} is not its box's")
    return label


def _check_page(edition, page, expected, rotation, verdicts, problems):
    """Lint one page's line; return (slots, label counts, verdict keys found)."""
    where = f"{edition} {page['page']}"
    if set(page) != {*PAGE_KEYS, "slots"}:
        problems.append(f"{where}: keys {sorted(page)}")
        return 0, Counter(), set()
    unread = page["size"] is None
    if page["rotation_clockwise"] != rotation or (
        any(page[k] is not None for k in ("column", "lines", "line_bands"))
        if unread
        else not (
            isinstance(page["size"], list)
            and len(page["size"]) == 2
            and isinstance(page["column"], list)
            and _bands_ok(page)
        )
    ):
        problems.append(f"{where}: bad rotation, size, column, lines or line bands")
        return 0, Counter(), set()
    rows = page["slots"]
    if [row[:4] for row in rows] != [
        [s["bkid"], s["c"], s["v"], s["p"]] for s in expected
    ]:
        problems.append(f"{where}: its slots are not the page index's, in order")
        return len(rows), Counter(), set()
    labels, found, repeats, last_line = Counter(), set(), Counter(), 0
    for row, slot in zip(rows, expected):
        atom = tuple(row[:4])
        repeats[atom] += 1
        say = f"{where} {' '.join(map(str, atom))}"
        key = edition, page["page"], atom, repeats[atom]
        if key in verdicts:
            found.add(key)
        label = _check_slot(say, row, slot, page, verdicts.get(key), problems)
        if label is None:
            continue
        labels[label] += 1
        if label == SURE and type(row[5]) is int:
            # Sure words are in the order of the text, line by line.
            if row[5] < last_line:
                problems.append(
                    f"{say}: a sure word on line {row[5]} after {last_line}"
                )
            last_line = row[5]
    return len(rows), labels, found


def check_word_files(books, problems):
    """Lint the three editions' word files and the verdict list; return their counts.

    Every page line names a page that has a page record, once, in the page index's order;
    its slots are the page index's (``Slots.page_slots``), in order; each slot has a label,
    and a box inside the image unless it is not found, a second place only if it is unsure,
    and its box's line (``line_of``); sure words never go back a line; kq marks exactly the
    slots drawn from a ketiv/qere; a box drawn by eye in box-verdicts.json is its slot's,
    as sure; and every entry of box-verdicts.json names a slot that exists.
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
            n, labels, keys = _check_page(
                edition,
                page,
                slots.page_slots(edition, page["page"]),
                known[page["page"]],
                verdicts,
                problems,
            )
            totals["slots"] += n
            totals += labels
            found |= keys
        counts[edition] = {**{label: 0 for label in LABELS}, **totals}
    for key in sorted(set(verdicts) - found):
        problems.append(f"box-verdicts.json: {key} names no slot in a word file")
    return counts
