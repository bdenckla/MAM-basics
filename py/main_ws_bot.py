"""Dispatch Wikisource bot tools.

Subcommands:
    real
                Edit Hebrew Wikisource pages via pywikibot.  Unrecognized
                arguments are passed through to pywikibot (e.g. -dir:...).
    proto
                Run the same edit flow against local files instead of the live
                site.
    intro
                Edit pages of MAM's introduction via pywikibot, selecting them by
                their in/mam-ws-intro/manifest.json keys rather than by book.
    pages
                Edit other pages of MAM via pywikibot, such as the books' index
                pages, naming each by its exact title, and saving only over the
                revision that its edits were cut from; or create a page that does
                not exist, such as a new template's.
    miqra-mevoar
                Create or update the base-chapter pages of Miqra Mevoar via
                pywikibot, from the tracked JSON in in/miqra-mevoar/, selecting
                them by --book and --chapters.
    miqra-mevoar-index
                Complete Miqra Mevoar's base-chapter index via pywikibot, so that
                it links every chapter that MAM-simple has, saving only over the
                reviewed revision that --base-revid names.
    miqra-mevoar-display
                Create or update Miqra Mevoar's display pages via pywikibot, each a
                book or a part of one, from MAM-simple and the tracked JSON, or for
                the Torah the places of the headings in its base chapters, selecting
                them by --page. It updates a page that exists only where the page
                differs from the generated text in no more than its block of title
                and navigation and its category line, and it adds a block to Avi's
                pages for the Five Megillot, which it did not make, only where
                --page names them.

Examples:
    .venv/Scripts/python.exe py/main_ws_bot.py proto --edits path.json
    .venv/Scripts/python.exe py/main_ws_bot.py intro --edits path.json -dir:$env:USERPROFILE/.pywikibot --no-save
    .venv/Scripts/python.exe py/main_ws_bot.py pages --edits path.json -dir:$env:USERPROFILE/.pywikibot --no-save
    .venv/Scripts/python.exe py/main_ws_bot.py miqra-mevoar --book yehoshua --chapters 1-2 -dir:$env:USERPROFILE/.pywikibot --no-save
    .venv/Scripts/python.exe py/main_ws_bot.py miqra-mevoar --book yehoshua --chapters 1-2 -dir:$env:USERPROFILE/.pywikibot --summary "..."
    .venv/Scripts/python.exe py/main_ws_bot.py miqra-mevoar-index -dir:$env:USERPROFILE/.pywikibot --no-save
    .venv/Scripts/python.exe py/main_ws_bot.py miqra-mevoar-index -dir:$env:USERPROFILE/.pywikibot --base-revid 3084327 --summary "..."
    .venv/Scripts/python.exe py/main_ws_bot.py miqra-mevoar-display -dir:$env:USERPROFILE/.pywikibot --no-save
    .venv/Scripts/python.exe py/main_ws_bot.py miqra-mevoar-display -dir:$env:USERPROFILE/.pywikibot --summary "..."
    .venv/Scripts/python.exe py/main_ws_bot.py real --edits path.json -dir:$env:USERPROFILE/.pywikibot
    .venv/Scripts/python.exe py/main_ws_bot.py real --edits path.json -dir:$env:USERPROFILE/.pywikibot --no-post-download
    .venv/Scripts/python.exe py/main_ws_bot.py real --edits path.json -dir:$env:USERPROFILE/.pywikibot --no-save
    .venv/Scripts/python.exe py/main_ws_bot.py real --edits path.json -dir:$env:USERPROFILE/.pywikibot --identity-run
"""

import argparse
import sys

from subcommands import ws_bot_intro
from subcommands import ws_bot_miqra_mevoar
from subcommands import ws_bot_miqra_mevoar_display
from subcommands import ws_bot_miqra_mevoar_index
from subcommands import ws_bot_pages
from subcommands import ws_bot_proto
from subcommands import ws_bot_real
from ws import ws_download_selector as wsds


def main() -> None:
    # Wikisource page titles are Hebrew, and they reach stderr: a --no-save run
    # names every chapter that would change. Redirected or piped on Windows,
    # those streams encode as cp1252 and the report dies of UnicodeEncodeError
    # instead of being read.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = build_parser()
    args, extra_args = parser.parse_known_args()
    if extra_args and not getattr(args, "allow_extra_args", False):
        parser.error(f"unrecognized arguments: {' '.join(extra_args)}")
    # The intro subcommand selects pages by key, pages by the titles its edit file
    # names, miqra-mevoar by its own --book and --chapters, miqra-mevoar-display by its
    # own --page, and miqra-mevoar-index has one page; none has the chapter bot's
    # selector.
    if args.selector_parser is not None:
        wsds.validate_selector_args(args, args.selector_parser)
    args.func(args, extra_args)


def build_parser() -> argparse.ArgumentParser:
    """The fully-configured parser, so a test can read the subcommands off it."""
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="subcommand", metavar="SUBCOMMAND")
    subparsers.required = True

    real_parser = subparsers.add_parser(
        "real",
        help="Edit Hebrew Wikisource pages via pywikibot.",
    )
    real_parser.add_argument("--edits", required=True)
    real_parser.add_argument(
        "--no-post-download",
        action="store_true",
        help=(
            "Skip the automatic post-run download, which, when the run changed a"
            " chapter, refreshes the 36 declared special pages and downloads the"
            " modified chapters to in/mam-ws"
        ),
    )
    save_mode_group = real_parser.add_mutually_exclusive_group()
    save_mode_group.add_argument(
        "--no-save",
        action="store_true",
        help=(
            "Process edits without saving pages; fail if any chapter would change "
            "(useful for dry-run validation of a targeted bot)"
        ),
    )
    save_mode_group.add_argument(
        "--identity-run",
        action="store_true",
        help=(
            "Run a true identity/null bot: no processing and no saves "
            "(useful for exercising non-edit run plumbing)"
        ),
    )
    wsds.add_selector_opts(real_parser)
    real_parser.set_defaults(
        func=_run_real,
        allow_extra_args=True,
        selector_parser=real_parser,
    )

    proto_parser = subparsers.add_parser(
        "proto",
        help="Run the local-file bot prototype.",
    )
    proto_parser.add_argument("--edits")
    wsds.add_selector_opts(proto_parser)
    proto_parser.set_defaults(
        func=_run_proto,
        allow_extra_args=False,
        selector_parser=proto_parser,
    )

    intro_parser = subparsers.add_parser(
        "intro",
        help="Edit pages of MAM's introduction via pywikibot.",
    )
    intro_parser.add_argument("--edits", required=True)
    intro_parser.add_argument(
        "--no-post-download",
        action="store_true",
        help="Skip refreshing in/mam-ws-intro/ after a run that saved a page",
    )
    intro_parser.add_argument(
        "--no-save",
        action="store_true",
        help="Apply the edits without saving; fail if any page would change",
    )
    intro_parser.set_defaults(
        func=_run_intro,
        allow_extra_args=True,
        selector_parser=None,
    )

    pages_parser = subparsers.add_parser(
        "pages",
        help="Edit or create other pages of MAM, named by exact title, via pywikibot.",
    )
    pages_parser.add_argument("--edits", required=True)
    pages_parser.add_argument(
        "--no-save",
        action="store_true",
        help="Apply the edits without saving; fail if any page would change",
    )
    pages_parser.set_defaults(
        func=_run_pages,
        allow_extra_args=True,
        selector_parser=None,
    )

    miqra_mevoar_parser = subparsers.add_parser(
        "miqra-mevoar",
        help="Create or update Miqra Mevoar's base chapters via pywikibot.",
    )
    miqra_mevoar_parser.add_argument(
        "--book",
        action="append",
        required=True,
        metavar="STEM",
        help="A book, by its Word file's stem, such as yehoshua; may be repeated",
    )
    miqra_mevoar_parser.add_argument(
        "--chapters",
        metavar="FIRST-LAST",
        help=(
            "The chapters of a single --book to select, by their numbers, which must be"
            " within its tracked record, such as 1-2, or 40-41 for Isaiah's"
        ),
    )
    miqra_mevoar_parser.add_argument(
        "--no-save",
        action="store_true",
        help="Save nothing; fail if any page would be created or updated",
    )
    miqra_mevoar_parser.add_argument(
        "--summary",
        help="The edit summary, required unless --no-save",
    )
    miqra_mevoar_parser.set_defaults(
        func=_run_miqra_mevoar,
        allow_extra_args=True,
        selector_parser=None,
    )

    miqra_mevoar_index_parser = subparsers.add_parser(
        "miqra-mevoar-index",
        help="Complete Miqra Mevoar's base-chapter index via pywikibot.",
    )
    miqra_mevoar_index_parser.add_argument(
        "--no-save",
        action="store_true",
        help="Save nothing; fail if the index would change",
    )
    miqra_mevoar_index_parser.add_argument(
        "--base-revid",
        type=int,
        metavar="REVID",
        help="The revision whose diff was reviewed, required unless --no-save",
    )
    miqra_mevoar_index_parser.add_argument(
        "--summary",
        help="The edit summary, required unless --no-save",
    )
    miqra_mevoar_index_parser.set_defaults(
        func=_run_miqra_mevoar_index,
        allow_extra_args=True,
        selector_parser=None,
    )

    miqra_mevoar_display_parser = subparsers.add_parser(
        "miqra-mevoar-display",
        help="Create or update Miqra Mevoar's display pages via pywikibot.",
    )
    miqra_mevoar_display_parser.add_argument(
        "--page",
        action="append",
        metavar="KEY",
        help=(
            "A display page by its key, such as hoshea, yehoshua-1 or, for a page"
            " that only takes a block, esther; may be repeated; every page of the"
            " generator's table PAGES when none is given"
        ),
    )
    miqra_mevoar_display_parser.add_argument(
        "--no-save",
        action="store_true",
        help=(
            "Save nothing; fail if any page would be created or updated, or if a"
            " generated page shows a missing page or uses more than 90%% of the"
            " limit on the post-expand include size"
        ),
    )
    miqra_mevoar_display_parser.add_argument(
        "--summary",
        help="The edit summary, required unless --no-save",
    )
    miqra_mevoar_display_parser.set_defaults(
        func=_run_miqra_mevoar_display,
        allow_extra_args=True,
        selector_parser=None,
    )
    return parser


def _run_real(args: argparse.Namespace, pywikibot_args) -> None:
    ws_bot_real.run(
        args.edits,
        wsds.selected_book_plans(args),
        pywikibot_args,
        post_download=not args.no_post_download,
        no_save=args.no_save,
        identity_run=args.identity_run,
    )


def _run_proto(args: argparse.Namespace, _extra_args) -> None:
    ws_bot_proto.almost_main(args.edits, wsds.selected_book_plans(args))


def _run_intro(args: argparse.Namespace, pywikibot_args) -> None:
    ws_bot_intro.run(
        args.edits,
        pywikibot_args,
        post_download=not args.no_post_download,
        no_save=args.no_save,
    )


def _run_pages(args: argparse.Namespace, pywikibot_args) -> None:
    ws_bot_pages.run(args.edits, pywikibot_args, no_save=args.no_save)


def _run_miqra_mevoar(args: argparse.Namespace, pywikibot_args) -> None:
    ws_bot_miqra_mevoar.run(
        args.book,
        args.chapters,
        pywikibot_args,
        summary=args.summary,
        no_save=args.no_save,
    )


def _run_miqra_mevoar_index(args: argparse.Namespace, pywikibot_args) -> None:
    ws_bot_miqra_mevoar_index.run(
        pywikibot_args,
        base_revid=args.base_revid,
        summary=args.summary,
        no_save=args.no_save,
    )


def _run_miqra_mevoar_display(args: argparse.Namespace, pywikibot_args) -> None:
    ws_bot_miqra_mevoar_display.run(
        args.page or [],
        pywikibot_args,
        summary=args.summary,
        no_save=args.no_save,
    )


if __name__ == "__main__":
    main()
