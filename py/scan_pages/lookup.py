"""Resolve exact censused page records; never open a viewer or guess a page.

``word_places`` adds, for Koren, the Simanim Tanakh and the Simanim Tiqqun, each atom's line
and box from the word index (``scan_pages.words``).
"""

import json

from scan_pages import census
from scan_pages import decalogue
from scan_pages import editions
from scan_pages import index_io
from scan_pages import page_kinds as pk
from scan_pages import text
from scan_pages import tiqqun
from scan_pages import words


class UncensusedError(ValueError):
    """The requested source range has not been completely censused."""


def resolve(index, bkid, chapter, verse, phrase=None, strand=None, *, rite=None):
    """Return page records or Tiqqun occurrences containing the requested atoms."""
    if rite is not None and strand is not None:
        raise ValueError("Choose a Tiqqun rite or a Decalogue strand")
    data = index.get("tiqqun") if index["edition"] == editions.SIMANIM_TIQQUN else None
    if data is not None:
        if strand == "e" and "elyon_body" not in data:
            raise UncensusedError(
                "Simanim Tiqqun: named elyon body lookup is unverified"
            )
        strand_by_suffix = {None: None, "t": pk.TAXTON, "e": pk.ELYON}
        if strand not in strand_by_suffix:
            raise ValueError(f"Unknown Decalogue strand: {strand}")
        return tiqqun.resolve(
            data,
            bkid,
            chapter,
            verse,
            phrase,
            strand=strand_by_suffix[strand],
            rite=rite,
        )
    if rite is not None:
        raise UncensusedError(f"{index['edition']}: Tiqqun rite lookup is unavailable")
    if strand is not None and "decalogue-ranges" in index:
        named = {"t": pk.TAXTON, "e": pk.ELYON}
        if strand not in named:
            raise ValueError(f"Unknown Decalogue strand: {strand}")
        reading = named[strand]
        if reading in index["decalogue-ranges"].get(bkid, {}):
            return decalogue.resolve(index, bkid, chapter, verse, phrase, reading)
    covered = sorted(
        {book for segment in index["segments"] for book in segment["bkids"]}
    )
    if strand is not None or bkid not in covered:
        available = ", ".join(covered) or "none"
        raise UncensusedError(
            f"{index['edition']}: requested range/strand is not censused; "
            f"censused ordinary-body books: {available}"
        )
    verses = text.book_atoms(bkid)
    recs = census.validate_book(index, bkid, verses)
    atoms = verses[chapter, verse]
    first, last = 1, len(atoms)
    if phrase is not None:
        start, _ = text.locate_phrase_span(verses, chapter, verse, phrase)
        first = start[2]
        last = first
    low, high = (chapter, verse, first), (chapter, verse, last)
    return [
        rec
        for rec in recs
        if (rec["startc"], rec["startv"], rec["startp"]) <= high
        and (rec["stopc"], rec["stopv"], rec["stopp"]) >= low
    ]


def _page_lines(edition, names):
    """The word file's lines for the pages named, parsed: {page: line}."""
    wanted = {
        f'{{"page":{json.dumps(name, ensure_ascii=False)},': name for name in names
    }
    found = {}
    with words.word_file_path(edition).open(encoding="utf-8") as source:
        next(source)  # the header
        for line in source:
            name = wanted.get(line[: line.find(",") + 1])
            if name is not None:
                found[name] = json.loads(line)
    return found


def word_places(edition, bkid, chapter, verse, phrase=None, *, rite=None):
    """Where the word index puts each atom of a verse, or of a phrase in it, in ``edition``.

    For each page that ``resolve`` returns for the verse, in its order, the page's fields
    from the word file (``scan_pages.words``) without its slots; its printed page, where the
    page index records one; the y-range of each line that has a placed box; and ``atoms``,
    one for each atom of the query on that page, with its ``slot``, its ``repeat`` and a
    ``status``:

    - 'placed': ``line``, ``box``, ``flags``, and ``lines``, [line, line];
    - 'doubtful', where ``words.doubtful`` says the box is in doubt (Ben's 296-2 A,
      2026-12-17): ``line``, ``flags``, the box as ``hint`` with ``box`` None, and
      ``lines``, the lines within ``words.NEAR_LINES`` of ``line`` that the page has. The
      word is on or near ``line``; the hint is no find;
    - 'unplaced': ``line`` and ``box`` None, and ``flags``;
    - 'unrecorded', where the word file lacks the page.

    Where the slot has 'ocr' (Ben's 296-8 A, 2026-12-18), the atom also has ``ocr_hint``,
    the box where OCR put it, from the page's ``ocr_boxes``: the word is on or near
    ``line`` or at the OCR hint, and neither box is a find.

    A phrase locates its atoms in the verse as ``resolve`` does. It renders nothing and
    opens nothing.
    """
    if edition not in words.WORD_EDITIONS:
        raise ValueError(f"no word index for {edition!r}")
    index = index_io.read_index(edition)
    recs = resolve(index, bkid, chapter, verse, rite=rite)
    verses = text.book_atoms(bkid)
    low, high = (chapter, verse, 1), (chapter, verse, len(verses[chapter, verse]))
    if phrase is not None:
        low, high = text.locate_phrase_span(verses, chapter, verse, phrase)
        if high[:2] != (chapter, verse):
            raise ValueError("a phrase that runs into the next verse is not supported")
    names = list(dict.fromkeys(rec["page"] for rec in recs))
    printed = {rec["page"]: rec.get("printed_page") for rec in recs}
    lines = _page_lines(edition, names)
    slots = words.Slots()
    places = []
    for name in names:
        page = lines.get(name)
        rows = page["slots"] if page else None
        place = {"page": name, "printed_page": printed[name]}
        ocr_hints = {}
        if page:
            place |= {
                key: page[key]
                for key in words.PAGE_KEYS
                if key not in ("page", "ocr_boxes")
            }
            place["line_bands"] = {
                row[4]: [row[6], row[8]] for row in rows if row[4] is not None
            }
            ocr_hints = {k: box for k, *box in page.get("ocr_boxes", [])}
        atoms, seen = [], {}
        for k, slot in enumerate(slots.page_slots(edition, name)):
            address = slot["bkid"], slot["c"], slot["v"], slot["p"]
            seen[address] = seen.get(address, 0) + 1
            if slot["bkid"] != bkid or not low <= address[1:] <= high:
                continue
            atom = {"slot": list(address), "repeat": seen[address]}
            if rows is None:
                atom["status"] = "unrecorded"
            else:
                row = rows[k]
                if tuple(row[:4]) != address:
                    raise ValueError(
                        f"{edition} {name}: the word file's slots are stale"
                    )
                line, box, flags = row[4], row[5:9], row[9]
                if line is None:
                    atom |= {"status": "unplaced", "line": None, "box": None}
                elif words.doubtful(flags, page["page_flags"]):
                    near = words.NEAR_LINES
                    atom |= {
                        "status": "doubtful",
                        "line": line,
                        "lines": [max(1, line - near), min(page["lines"], line + near)],
                        "box": None,
                        "hint": box,
                    }
                else:
                    atom |= {
                        "status": "placed",
                        "line": line,
                        "lines": [line, line],
                        "box": box,
                    }
                atom["flags"] = flags
                if k in ocr_hints:
                    atom["ocr_hint"] = ocr_hints[k]
            atoms.append(atom)
        if atoms:
            places.append(place | {"atoms": atoms})
    return places


def resolve_printed_forms(index, bkid, chapter, verse, phrase):
    """Return every recorded exact printed form at a verse, including counterparts."""
    atoms = text.letters_atoms(phrase)
    if not atoms:
        raise ValueError("Printed-form lookup requires a nonempty phrase")
    matches = [
        form
        for form in index.get("printed-forms", ())
        if form["bkid"] == bkid
        and tuple(form["first"][:2]) == (chapter, verse)
        and text.letters_atoms(" ".join(form["lines"])) == atoms
    ]
    if not matches:
        raise UncensusedError(
            f"{index['edition']}: no recorded printed form at {bkid} {chapter}:{verse}"
        )
    return matches
