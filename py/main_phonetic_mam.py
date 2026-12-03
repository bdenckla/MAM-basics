"""Closed export, rendering, validation and transient computation interfaces.

Subcommands:
    export
        Regenerate the public display books from MAM and the sidecar.
    render
        Render the tracked public display release, without private inputs.
    check
        Validate the complete public release and match the sidecar to MAM.
    import-sidecar
        Bootstrap the maintained sidecar through the private marks adapter.
    export-examples
        Regenerate the example display from the private test-page fixtures.
    compute
        Serve transient, versioned NDJSON computations on stdin and stdout.
"""

import argparse
import sys


def build_parser():
    """Describe the closed command set without running an operation."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("export", help="Export the public display release")
    commands.add_parser("render", help="Render only the tracked public display release")
    commands.add_parser("check", help="Validate the tracked release and sidecar")
    importer = commands.add_parser(
        "import-sidecar", help="Import the maintained shewa/dagesh sidecar"
    )
    importer.add_argument(
        "--replace-existing",
        action="store_true",
        help="Explicitly replace differing maintained entries with current source marks",
    )
    commands.add_parser("export-examples", help="Export the maintained example display")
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
        from phonetic_mam.sheva_dagesh_sidecar import validate_complete_sidecar

        validate_complete_sidecar()
        return validate_complete_release()
    if args.command == "import-sidecar":
        from phonetic_mam.sheva_dagesh_sidecar import import_sidecar

        return import_sidecar(replace_existing=args.replace_existing)
    if args.command == "export-examples":
        from phonetic_mam.private_source import export_examples

        return export_examples()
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
