"""Entry point for the scan-pages index. See doc/scan-pages.md.

Subcommands:
    survey
        Walk the five scan folders, classify every file, and write the tracked
        indexes at in/scan-pages/. Refuses, naming names, on any file it cannot
        classify or that OneDrive has left as a cloud-only placeholder.
    check
        Lint the tracked indexes. Needs the landed MAM-parsed product, and fails rather
        than skipping without it.

    lookup
        lookup <book> <chapter>:<verse>[t|e] [phrase] prints exact local scan
        links. The Simanim Tiqqun accepts --rite for an approved reading.
    census
        census <edition> <book> <edge-json> adopts a whole book's observed
        edges after phrase and contiguity checks.
    words
        words <edition> [--page FILE ...] runs the word locator over every page of
        Koren, the Simanim Tanakh or the Simanim Tiqqun that has a page record, or
        only over the pages named, reads each page with OCR (Tesseract), gives each word
        its box and one label, sure, likely, unsure or not found, and writes
        in/scan-pages/words/<edition>.jsonl, keeping the other pages' lines.
        Reads the scans and in/tessdata/; about 2 to 4 s a page.
    crops
        crops <book> <chapter>:<verse> [phrase] --out DIR writes, for each page of
        Koren, the Simanim Tanakh and the Simanim Tiqqun that holds the query, a PNG
        of its lines with the word index's boxes outlined, a doubtful box dashed and
        shown with two lines above and below its line, OCR's box dashed in blue where
        OCR put the atom elsewhere, and crops.json beside them.
        DIR must be a folder Git ignores or one outside every Git working tree. The
        Simanim Tiqqun accepts --rite.
"""

import argparse
import sys
import json
import re
from collections import Counter

from scan_pages import check
from scan_pages import survey
from scan_pages import census
from scan_pages import editions
from scan_pages import index_io
from scan_pages import lookup
from scan_pages import words
from mb_cmn import bib_locales


def _run_survey(args):
    reports = (
        survey.survey_editions(args.edition) if args.edition else survey.survey_all()
    )
    for report in reports:
        kinds = ", ".join(f"{k}={v}" for k, v in sorted(report["kinds"].items()))
        print(f"{report['edition']}: {report['files']} files; {kinds}")
        print(
            f"  books with body pages: {len(report['body_pages_per_book'])};"
            f" records: {report['recs']} on {report['rec_pages']} pages"
        )
        for anomaly in report["anomalies"]:
            print(f"  anomaly: {anomaly}")
    total = sum(report["files"] for report in reports)
    print(f"Wrote {len(reports)} indexes covering {total} files.")


def _run_check(_args):
    density_warnings = []
    counts = check.check_all(density_warnings=density_warnings)
    for warning in density_warnings:
        print(f"  density advisory: {warning}")
    for edition, tally in counts["words"].items():
        print(
            f"  word index {edition}: {tally['pages']} of {tally['recorded']} pages with"
            f" a page record, {tally['slots']} slots checked: "
            + ", ".join(f"{tally[label]} {label}" for label in words.LABELS)
        )
    print(
        f"check: {counts['editions']} editions, {counts['pages']} pages re-classified,"
        f" {counts['recs']} recs, {counts['segments']} segments. No problems."
    )


def _run_words(args):
    # The locator needs numpy and the scans, which no other subcommand does.
    from scan_pages import words_locate  # pylint: disable=import-outside-toplevel

    return 1 if words_locate.run(args.edition, args.page) else 0


def _run_crops(args):
    match = re.fullmatch(r"([1-9][0-9]*):([1-9][0-9]*)", args.cv)
    if match is None:
        raise ValueError("Expected chapter:verse")
    c, v = (int(n) for n in match.groups())
    # The crops need Pillow, which no other subcommand does.
    from scan_pages import words_crops  # pylint: disable=import-outside-toplevel

    entries = words_crops.write_crops(
        args.book, c, v, args.phrase, args.out, rite=args.rite
    )
    for entry in entries:
        if "error" in entry:
            print(f"{entry['edition']}: {entry['error']}")
            continue
        statuses = ", ".join(
            f"{n} {status}"
            for status, n in sorted(
                Counter(atom["status"] for atom in entry["atoms"]).items()
            )
        )
        print(
            f"{entry['edition']} {entry['page']} (printed page"
            f" {entry['printed_page']}): {entry['png'] or 'no crop'}; {statuses}"
        )
    return 0 if any(entry.get("png") for entry in entries) else 1


def _run_lookup(args):
    match = re.fullmatch(r"([1-9][0-9]*):([1-9][0-9]*)([te]?)", args.cv)
    if match is None:
        raise ValueError("Expected chapter:verse with optional t/e strand suffix")
    c, v, suffix = match.groups()
    if args.printed_form and (not args.phrase or suffix or args.rite):
        raise ValueError(
            "Printed-form lookup requires a phrase without a strand or rite"
        )
    selected = args.edition or editions.ALL_EDITION_IDS
    if args.rite:
        if args.edition and set(args.edition) != {editions.SIMANIM_TIQQUN}:
            raise ValueError("Rite lookup is available only for the Simanim Tiqqun")
        selected = (editions.SIMANIM_TIQQUN,)
    found = False
    for edition in selected:
        try:
            index = index_io.read_index(edition)
            reference = (args.book, int(c), int(v), args.phrase)
            if args.printed_form:
                recs = lookup.resolve_printed_forms(index, *reference)
            else:
                recs = lookup.resolve(index, *reference, suffix or None, rite=args.rite)
        except lookup.UncensusedError as error:
            print(error, file=sys.stderr)
            continue
        for page in dict.fromkeys(rec["page"] for rec in recs):
            print((editions.edition_dir(edition) / page).as_uri())
            found = True
    return 0 if found else 1


def _run_census(args):
    with open(args.edges, encoding="utf-8") as source:
        edges = json.load(source)
    count = census.run(args.edition, args.book, edges)
    print(f"{args.edition}: adopted {count} exact page records for {args.book}")


def build_parser():
    """Return the argument parser, buildable without running the program."""
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    subparsers = parser.add_subparsers(dest="subcommand", required=True)
    survey_parser = subparsers.add_parser(
        "survey", help="classify scan folders and refresh their indexes"
    )
    survey_parser.add_argument(
        "--edition", action="append", choices=editions.ALL_EDITION_IDS
    )
    subparsers.add_parser("check", help="lint the tracked indexes")
    lookup_parser = subparsers.add_parser(
        "lookup", help="print exact scan links for censused ranges"
    )
    lookup_parser.add_argument("book", choices=bib_locales.ALL_BK39_IDS)
    lookup_parser.add_argument("cv")
    lookup_parser.add_argument("phrase", nargs="?")
    lookup_parser.add_argument("--rite", help="approved Simanim Tiqqun reading ID")
    lookup_parser.add_argument(
        "--printed-form", action="store_true", help="match a recorded edition spelling"
    )
    lookup_parser.add_argument(
        "--edition", action="append", choices=editions.ALL_EDITION_IDS
    )
    census_parser = subparsers.add_parser(
        "census", help="adopt a complete book's observed page edges"
    )
    census_parser.add_argument("edition", choices=editions.ALL_EDITION_IDS)
    census_parser.add_argument("book", choices=bib_locales.ALL_BK39_IDS)
    census_parser.add_argument("edges")
    words_parser = subparsers.add_parser(
        "words",
        help="locate every word of an edition's pages on its scans, checked by OCR",
    )
    words_parser.add_argument("edition", choices=words.WORD_EDITIONS)
    words_parser.add_argument("--page", action="append", help="a scan's file name")
    crops_parser = subparsers.add_parser(
        "crops", help="crop a verse's lines from the word index's three editions"
    )
    crops_parser.add_argument("book", choices=bib_locales.ALL_BK39_IDS)
    crops_parser.add_argument("cv")
    crops_parser.add_argument("phrase", nargs="?")
    crops_parser.add_argument("--rite", help="approved Simanim Tiqqun reading ID")
    crops_parser.add_argument("--out", required=True, help="the folder for the crops")
    return parser


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    args = build_parser().parse_args()
    return {
        "survey": _run_survey,
        "check": _run_check,
        "lookup": _run_lookup,
        "census": _run_census,
        "words": _run_words,
        "crops": _run_crops,
    }[args.subcommand](args)


if __name__ == "__main__":
    sys.exit(main())
