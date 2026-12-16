"""Entry point for reading the Sheva-dagesh sidecar's distinctions off printed editions.

See ``py/sd_print/__init__.py`` for what the tools do and where their outputs live. Every
subcommand reads MAM-private, where the samples, results and review sheets are kept.

Subcommands:
    check-pilot
        Run the tools on the first print pilot's 24 words and compare them with its two
        agents' boxes and Claude's answers. Exits nonzero on a definite wrong answer.
    sample
        sample <name> [--words N] [--floor F] [--seed S] draws a stratified random
        sample of the sidecar's entries, leaving out the first pilot's words, into
        MAM-private's shadow/Sheva-dagesh-sidecar/<name>/: sample.json (what to read
        and where), key.json (the sidecar's answers) and census.json. With --left-out
        [--absent-share A], it draws instead about N words, counted once for each
        edition, from the entries that session 258's tools left out
        (``sample.draw_left_out``).
    run
        run <name> locates and reads the sample in <name>/sample.json, and writes
        results.json and the review sheets under <name>/sheets/.
"""

import argparse
import json
import sys

from sd_print import pilot
from sd_print import sample


def _write_json(path, data):
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def _run_check_pilot(_args):
    lines, failures = pilot.check_first_pilot()
    print("\n".join(lines))
    return 1 if failures else 0


def _run_sample(args):
    out = pilot.sidecar_shadow() / args.name
    if (out / "sample.json").exists():
        raise FileExistsError(f"{out / 'sample.json'} exists; choose another name")
    out.mkdir(exist_ok=True)
    if args.left_out:
        words, key, census = sample.draw_left_out(
            args.words, args.absent_share, args.seed
        )
        drawn = (
            f"py/main_sd_print.py sample --left-out with seed {args.seed}:"
            f" {len(words)} words from MAM-basics' Sheva-dagesh-sidecar, a third for each"
            f" edition, each read in that edition only, drawn from the entries whose"
            f" letters are two or more of their verse's atoms or none of them, which"
            f" session 258's tools left out."
        )
    else:
        words, key, census = sample.draw(
            args.words, args.floor, args.seed, pilot.first_pilot_words()
        )
        drawn = (
            f"py/main_sd_print.py sample with seed {args.seed}: {len(words)} words from"
            f" MAM-basics' Sheva-dagesh-sidecar, at random within each kind of site,"
            f" leaving out the first print pilot's words."
        )
    description = (
        f"Print sample drawn by {drawn} word is MAM's pointing with both distinctions"
        f" folded to ordinary shewa and dagesh. atom_in_verse counts MAM's letter atoms"
        f" split on spaces and maqaf, from 1; letter_number counts the word's letters from"
        f" 1. pages come from MAM-basics' scan-pages index; read lists the editions to"
        f" read, Koren only where a site is a shewa."
    )
    _write_json(out / "sample.json", {"description": description, "words": words})
    _write_json(
        out / "key.json", {"description": "The sidecar's answers.", "words": key}
    )
    _write_json(out / "census.json", census)
    print(json.dumps(census, ensure_ascii=False, indent=1))
    return 0


def _run_run(args):
    doc = pilot.run(pilot.sample_dir(args.name))
    print(
        f"{doc['words']} words, {doc['word_editions']} word-editions on {len(doc['pages'])}"
        f" pages in {doc['seconds']} s ({doc['seconds_with_sheets']} s with the sheets)"
    )
    return 0


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    subparsers = parser.add_subparsers(dest="subcommand", required=True)
    subparsers.add_parser("check-pilot", help="check the tools against the first pilot")
    sample_parser = subparsers.add_parser("sample", help="draw a print sample")
    sample_parser.add_argument("name")
    sample_parser.add_argument("--words", type=int, default=150)
    sample_parser.add_argument("--floor", type=int, default=10)
    sample_parser.add_argument("--seed", type=int, default=258)
    sample_parser.add_argument("--left-out", action="store_true")
    sample_parser.add_argument("--absent-share", type=float, default=0.3)
    run_parser = subparsers.add_parser("run", help="locate and read a print sample")
    run_parser.add_argument("name")
    return parser


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    args = build_parser().parse_args()
    return {
        "check-pilot": _run_check_pilot,
        "sample": _run_sample,
        "run": _run_run,
    }[
        args.subcommand
    ](args)


if __name__ == "__main__":
    sys.exit(main())
