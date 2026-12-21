"""Entry point for reading the Sheva-dagesh sidecar's distinctions off scans of paper editions.

See ``py/sd_editions/__init__.py`` for what the tools do and where their outputs live. Every
subcommand reads MAM-private, where the samples, results and review sheets are kept.

Subcommands:
    check-pilot
        Run the tools on the first pilot's 24 words and compare them with its two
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
        results.json, page-words.jsonl and the review sheets under <name>/sheets/. With
        --no-sheets, for the full check, it makes no sheets, writes the record of every
        word's place in a file for each edition, page-words-<edition>.jsonl, so that no
        file exceeds 50 MB, prints its progress, and records a page that raises an
        error, its words not placed, rather than stopping.
    population
        population <name> --entries N --varikas M takes, for the full check, every entry
        of the sidecar as a word and every letter of MAM's text that has a varika as a
        site (``sample.population``), into <name>/: sample.json, key.json and
        census.json. It fails unless it finds N entries and M letters with a varika.
    select
        select <name> [--random R] [--seed S] chooses, from <name>/results.json and
        key.json, the sites for an agent to confirm (``confirm.choose``): every site
        whose definite answer differs from the key, every site the reader answers
        other or unreadable, every site of the Simanim Tiqqun where it agrees with the
        key on a dagesh qal, and R other placed sites at random. It writes
        <name>/confirm/selection.json, for Claude only, and confirm/sample.json, runs
        the tools with sheets on that sample into confirm/, and lists the word-editions
        not placed in confirm/not-placed.md.
    export-comparison
        Writes the full check's comparison, with the thirteen later records that change
        it, as a public extract, MAM-basics' sheva-dagesh-editions/sites.json; cuts a
        crop of the scan for each site that does not agree in the same notation, and for
        each site at the letters where the variants of MAM's qamats template differ,
        where the locator placed the word and Codex found the letter, into
        sheva-dagesh-editions/img/ (``public_extract``); and renders the page,
        sheva-dagesh-editions/index.html, and its results page of the qamats template's
        variants, qamats-variants.html, from them, and the static pages of chosen sites
        in the published site's gh-pages/sheva-dagesh-subsets/ (``comparison_page``).
"""

import argparse
import json
import sys

from sd_editions import confirm
from sd_editions import pilot
from sd_editions import public_extract
from sd_editions import sample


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
            f"py/main_sd_editions.py sample --left-out with seed {args.seed}:"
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
            f"py/main_sd_editions.py sample with seed {args.seed}: {len(words)} words from"
            f" MAM-basics' Sheva-dagesh-sidecar, at random within each kind of site,"
            f" leaving out the first pilot's words."
        )
    description = (
        f"Sample drawn by {drawn} word is MAM's pointing with both distinctions"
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
    if args.no_sheets:
        doc = pilot.run(
            pilot.sample_dir(args.name),
            make_tiles=False,
            page_words="a file for each edition",
            keep_going=True,
        )
    else:
        doc = pilot.run(pilot.sample_dir(args.name))
    print(
        f"{doc['words']} words, {doc['word_editions']} word-editions on {len(doc['pages'])}"
        f" pages in {doc['seconds']} s ({doc['seconds_with_sheets']} s with the sheets);"
        f" {doc['page_errors']} pages raised an error"
    )
    return 0


def _run_population(args):
    out = pilot.sidecar_shadow() / args.name
    for name in ("sample.json", "key.json", "census.json"):
        if (out / name).exists():
            raise FileExistsError(f"{out / name} exists; choose another name")
    words, key, census = sample.population(
        {"entries": args.entries, "letters with a varika": args.varikas}
    )
    census |= pilot.workload(words)
    out.mkdir(exist_ok=True)
    description = (
        "The full check's population, from py/main_sd_editions.py population: every"
        " entry of MAM-basics' Sheva-dagesh-sidecar as a word, and every letter of MAM's"
        " text that has a varika as a site, joined to its atom's entry where there is one"
        " and otherwise a word of its own. word is MAM's pointing with both distinctions"
        " folded to ordinary shewa and dagesh. atom_in_verse counts MAM's letter atoms"
        " split on spaces and maqaf, from 1; letter_number counts the word's letters from"
        " 1. pages come from MAM-basics' scan-pages index; read lists the editions to"
        " read, Koren only where a site is a shewa."
    )
    _write_json(out / "sample.json", {"description": description, "words": words})
    _write_json(
        out / "key.json",
        {
            "description": (
                "The sidecar's answers; at a letter with a varika, SDS's rule's answer,"
                " a vocal shewa."
            ),
            "words": key,
        },
    )
    _write_json(out / "census.json", census)
    print(json.dumps(census, ensure_ascii=False, indent=1))
    return 0


def _run_select(args):
    summary = confirm.choose(pilot.sample_dir(args.name), args.random, args.seed)
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0


def _run_export_comparison(_args):
    summary = public_extract.export()
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    subparsers = parser.add_subparsers(dest="subcommand", required=True)
    subparsers.add_parser("check-pilot", help="check the tools against the first pilot")
    sample_parser = subparsers.add_parser("sample", help="draw a sample")
    sample_parser.add_argument("name")
    sample_parser.add_argument("--words", type=int, default=150)
    sample_parser.add_argument("--floor", type=int, default=10)
    sample_parser.add_argument("--seed", type=int, default=258)
    sample_parser.add_argument("--left-out", action="store_true")
    sample_parser.add_argument("--absent-share", type=float, default=0.3)
    run_parser = subparsers.add_parser("run", help="locate and read a sample")
    run_parser.add_argument("name")
    run_parser.add_argument("--no-sheets", action="store_true")
    population_parser = subparsers.add_parser(
        "population", help="take the full check's population"
    )
    population_parser.add_argument("name")
    population_parser.add_argument("--entries", type=int, required=True)
    population_parser.add_argument("--varikas", type=int, required=True)
    select_parser = subparsers.add_parser(
        "select", help="choose the sites for an agent to confirm"
    )
    select_parser.add_argument("name")
    select_parser.add_argument("--random", type=int, default=600)
    select_parser.add_argument("--seed", type=int, default=258)
    subparsers.add_parser(
        "export-comparison",
        help="write the full check's comparison as a public extract, crops and a page",
    )
    return parser


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    args = build_parser().parse_args()
    return {
        "check-pilot": _run_check_pilot,
        "sample": _run_sample,
        "run": _run_run,
        "population": _run_population,
        "select": _run_select,
        "export-comparison": _run_export_comparison,
    }[args.subcommand](args)


if __name__ == "__main__":
    sys.exit(main())
