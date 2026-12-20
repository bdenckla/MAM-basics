"""Closed export, rendering, validation and transient computation interfaces.

Subcommands:
    export
        Match the source-shaped sidecar to MAM and regenerate the public display
        books.
    render
        Render the tracked public display release, without private inputs.
    check
        Validate the public release and match the source-shaped sidecar to MAM.
    sds-golden
        Generate disposable SDS golden cases for public inputs.
    export-examples
        Regenerate the example display from the private test-page fixtures.
    change-log
        Regenerate Phonetic MAM's change log, gh-pages/phonetic-mam/change-log/, from
        the stored boundaries in in/phonetic-mam-historical/ and the current tree.
        --check fails if a tracked file of it is stale; --store NAME stores HEAD as the
        end of MAM's release NAME first, which py/main_diff.py mpplus --pin does itself.
    compute
        Serve transient, versioned NDJSON computations on stdin and stdout.
"""

import argparse
from pathlib import Path
import sys


def _golden_arguments(commands):
    from mb_cmn.bib_locales import ALL_BK39_IDS

    golden = commands.add_parser("sds-golden", help="Write SDS golden cases as NDJSON")
    selection = golden.add_mutually_exclusive_group(required=True)
    selection.add_argument("--book", choices=ALL_BK39_IDS, help="Select one MAM book")
    selection.add_argument("--all-books", action="store_true", help="Select the corpus")
    golden.add_argument("--output-dir", type=Path, required=True)
    golden.add_argument(
        "--source-revision", required=True, help="Public revision of MAM-parsed plus"
    )
    golden.add_argument(
        "--sidecar-revision", help="Public sidecar revision if different"
    )
    golden.add_argument(
        "--mam-parsed-dir", type=Path, help="Directory containing plus/"
    )
    golden.add_argument(
        "--sidecar-dir", type=Path, help="Directory containing the sidecar's files"
    )


def build_parser():
    """Describe the closed command set without running an operation."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("export", help="Export the public display release")
    commands.add_parser("render", help="Render only the tracked public display release")
    commands.add_parser(
        "check", help="Validate the tracked release and the source-shaped sidecar"
    )
    _golden_arguments(commands)
    commands.add_parser("export-examples", help="Export the maintained example display")
    change_log = commands.add_parser(
        "change-log", help="Regenerate Phonetic MAM's change log"
    )
    mode = change_log.add_mutually_exclusive_group()
    mode.add_argument(
        "--check", action="store_true", help="Fail if a tracked file of it is stale"
    )
    mode.add_argument(
        "--store",
        metavar="NAME",
        help="Store HEAD as the end of MAM's release NAME, then regenerate",
    )
    commands.add_parser(
        "compute", help="Serve transient NDJSON computations on stdin/stdout"
    )
    return parser


def almost_main(argv=None):
    """Dispatch one explicit operation; imports preserve the private-input boundary."""
    args = build_parser().parse_args(argv)
    if args.command == "compute":
        from phonetic_mam.compute import serve

        return serve()
    if args.command == "export":
        from phonetic_mam.exporter import export_release

        return export_release()
    if args.command == "render":
        from phonetic_mam.publication import render

        return render()
    if args.command == "check":
        from phonetic_mam.release import validate_complete_release
        from phonetic_mam.source_sidecar import validate_complete_sidecar

        validate_complete_sidecar()
        return validate_complete_release()
    if args.command == "sds-golden":
        from phonetic_mam.sds_golden import generate

        books = (args.book,) if args.book is not None else None
        output = generate(
            args.output_dir,
            books=books,
            source_revision=args.source_revision,
            sidecar_revision=args.sidecar_revision,
            mam_parsed_dir=args.mam_parsed_dir,
            sidecar_dir=args.sidecar_dir,
        )
        print(output)
        return output
    if args.command == "export-examples":
        from phonetic_mam.private_source import export_examples

        return export_examples()
    if args.command == "change-log":
        from phonetic_mam import change_log

        if args.check:
            return change_log.check_all()
        if args.store is not None:
            return change_log.store_and_regenerate(args.store)
        return change_log.run_all()
    raise ValueError("unknown Phonetic MAM operation")


def main():
    """Use UTF-8 for both Windows and POSIX pipes.

    Standard input keeps an undecodable byte as an escape, so that the compute
    stream rejects only the line that holds it (``compute.serve``), and ends a line
    only at LF, so that a carriage return, which JSON allows between tokens, does
    not split a request line in two on Windows.
    """
    # No command-line run writes import caches into either repository, as
    # doc/phonetic-mam-compute.md promises of compute. Set here, before almost_main
    # imports anything, rather than at import, so that an importer such as
    # py/main_0_mega.py keeps its own bytecode caching.
    sys.dont_write_bytecode = True
    sys.stdin.reconfigure(encoding="utf-8", errors="surrogateescape", newline="\n")
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    return almost_main()


if __name__ == "__main__":
    main()
