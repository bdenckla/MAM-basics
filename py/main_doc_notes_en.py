"""
Work on the English of MAM's doc-notes, the data of MAM-doc-notes-en/.

MAM-doc-notes-en/README.md describes the data and how a book is translated. The edition that shows
the English is py/main_mam_with_engdoc.py's.

Subcommands:
    check
        Make every check of py/doc_notes_en/checks.py, print the problems and the day's counts, and
        fail if there is a problem.
    sheet
        Write a book's facing sheet to .novc/doc-notes-en/: each doc-note's verse and lemma, and
        each doc-part's Hebrew and English.
    take
        Put a draft of a book's English into the data. The draft is a JSON file that gives the
        English of doc-parts by their numbers in the sheet, with a slot such as @1 for each pointed
        quotation. A null with a why that begins "untranslated: " marks a doc-part whose English has
        to wait.
    fill
        Give English to each doc-part, of every book, whose pattern already has English.

    take and fill also drop each entry that no doc-part uses any more, once every doc-part of its
    verse has English, and write the tables.

    tables
        Write MAM-doc-notes-en/tables/, which has what the terms, the sigla and the signs of the data
        stand for. Run it after a change to the hover of one of them; check fails until then.
    finish
        Record that a book is finished, today, New York time. It refuses while a doc-part of the
        book has neither English nor a mark that says why it has none.
"""

import argparse
import datetime
import sys
from pathlib import Path

from doc_notes_en import behind, checks, data, fill, parts, sheet, tables
from mb_cmn import bib_locales as tbn
from mb_cmn import new_york_time


def check():
    """Print the problems and the counts, and return the exit status."""
    problems = checks.problems()
    for problem in problems:
        print(problem)
    books = parts.read_books(tbn.ALL_BK39_IDS)
    total = with_english = finished = 0
    for bk39id in tbn.ALL_BK39_IDS:
        doc_parts = parts.doc_parts(bk39id, books)
        book = data.read_book(bk39id)
        lacking = {(x.cv, x.he) for x in behind.without_english(book, doc_parts)}
        needed = [x for x in doc_parts if x.he is not None]
        total += len(needed)
        with_english += sum((x.cv, x.he) not in lacking for x in needed)
        finished += book["finished"] is not None
        if lacking:
            print(f"{bk39id}: {len(lacking)} behind; see {behind.PATH.name}")
    print(
        f"{len(problems)} problem(s); {with_english} of {total} doc-parts have English;"
        f" {finished} of {len(tbn.ALL_BK39_IDS)} books are finished"
    )
    return 1 if problems else 0


def write_sheet(bk39id):
    """Write a book's sheet."""
    print(sheet.write(bk39id, _doc_parts(bk39id)))


def take(bk39id, draft):
    """Put a draft's English into the data, unless one of its entries has a problem."""
    doc_parts = _doc_parts(bk39id)
    added = sheet.entries_from_draft(draft, doc_parts)
    problems = [
        f"{entry['cv']} {entry['he']!r} -> {entry['en']!r}: {problem}"
        for entry in added.values()
        for problem in checks.problems_of(entry)
    ]
    if problems:
        print("\n".join(problems))
        print(f"{len(problems)} problem(s): nothing taken")
        return 1
    _write(data.read_book(bk39id), doc_parts, added, "taken")
    write_tables()
    return 0


def fill_all():
    """Give English to each doc-part whose pattern has it, in every book."""
    items = {x: data.read_book(x) for x in tbn.ALL_BK39_IDS}
    # A mark has no English to give.
    entries = [
        entry
        for book in items.values()
        for entry in data.with_english(book["entries"]).values()
    ]
    patterns, ambiguous = fill.patterns(entries)
    for hebrew, renderings in ambiguous.items():
        print(f"not filled, with {len(renderings)} renderings: {hebrew!r}")
    books = parts.read_books(tbn.ALL_BK39_IDS)
    for bk39id, book in items.items():
        doc_parts = parts.doc_parts(bk39id, books)
        added = {}
        for doc_part in behind.without_english(book, doc_parts):
            english = fill.english_from(patterns, doc_part.he)
            if english is None:
                continue
            entry = {"cv": doc_part.cv, "he": doc_part.he, "en": english}
            if problems := checks.problems_of(entry):
                print(f"not filled: {bk39id} {entry}: {problems}")
                continue
            added[doc_part.cv, doc_part.he] = entry
        _write(book, doc_parts, added, "filled")
    write_tables()


def _write(book, doc_parts, added, verb):
    """Write a book with the added entries and without those that no doc-part uses, if that
    changes it, and say how many of each there were."""
    new = data.with_entries(book, doc_parts, added)
    if new == book:
        return
    data.write_book(new)
    kept = {(x["cv"], x["he"]) for x in new["entries"]}
    dropped = [x for x in book["entries"] if (x["cv"], x["he"]) not in kept]
    print(f"{book['book']}: {len(added)} entries {verb}, {len(dropped)} dropped")
    for entry in dropped:
        print(f"  dropped: {entry['cv']} {entry['he']!r}")


def write_tables():
    """Write the tables, and say which of them this changed."""
    print(f"tables changed: {', '.join(tables.write()) or 'none'}")


def finish(bk39id):
    """Record today as the date on which a book was finished."""
    book = data.read_book(bk39id)
    marked = data.marks(book["entries"])
    lacking = [
        x
        for x in behind.without_english(book, _doc_parts(bk39id))
        if (x.cv, x.he) not in marked
    ]
    if lacking:
        for doc_part in lacking:
            print(f"no English: {doc_part.cv} {doc_part.he!r}")
        return 1
    now = datetime.datetime.now(datetime.timezone.utc)
    today = new_york_time.new_york_date(now).isoformat()
    data.write_book({**book, "finished": today})
    print(f"{bk39id} finished on {new_york_time.labelled(today)}")
    return 0


def _doc_parts(bk39id):
    return parts.doc_parts(bk39id, parts.read_books((bk39id,)))


def build_parser():
    """The parser of the command line."""
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    subparsers = parser.add_subparsers(dest="subcommand", required=True)
    subparsers.add_parser("check", help="check the data and count what it has")
    subparsers.add_parser("fill", help="fill in what a pattern gives")
    subparsers.add_parser("tables", help="write the tables of what the constructs mean")
    of_a_book = [
        subparsers.add_parser("sheet", help="write a book's facing sheet"),
        take_parser := subparsers.add_parser("take", help="put a draft into the data"),
        subparsers.add_parser("finish", help="record that a book is finished"),
    ]
    for subparser in of_a_book:
        subparser.add_argument("book", choices=tbn.ALL_BK39_IDS, metavar="BOOK")
    take_parser.add_argument("draft", type=Path, help="the draft's JSON file")
    return parser


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    args = build_parser().parse_args()
    if args.subcommand == "check":
        sys.exit(check())
    elif args.subcommand == "sheet":
        write_sheet(args.book)
    elif args.subcommand == "take":
        sys.exit(take(args.book, args.draft))
    elif args.subcommand == "fill":
        fill_all()
    elif args.subcommand == "tables":
        write_tables()
    elif args.subcommand == "finish":
        sys.exit(finish(args.book))
    else:
        raise ValueError(f"unknown subcommand {args.subcommand}")


if __name__ == "__main__":
    main()
