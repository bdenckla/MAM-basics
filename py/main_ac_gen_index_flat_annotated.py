"""Generate index-flat-annotated.json from index-flat-corrected.json.

This maintains the page-level index of the Aleppo Codex under ``aleppo/`` from retained
JSON, and reads no manuscript image, so it is the one Aleppo program that outlived the
codex-index image work retired on 2026-09-26.

Adds two fields to each page record in the body, and gives some verses in several
versification traditions, as "Verses in several versification traditions" below
says.  The two fields:

  de_start_whole: True  — the start verse is completely present on this page.
                  False — the start verse is only partially present (the page
                          begins mid-verse).
                  None  — cannot be determined from available evidence.

  de_end_whole:   True  — the end verse is completely present on this page.
                  False — the end verse is only partially present (the page
                          ends mid-verse).
                  None  — cannot be determined from available evidence.

Inference rules
---------------
For **non-gap boundaries** the wholeness is inferred from adjacent records:

  * A page's *end* verse is partial if the next page's *start* verse is the
    same triple [book, ch, v] and no gap intervenes.  Otherwise it is whole.
  * A page's *start* verse is partial if the previous page's *end* verse is
    the same triple and no gap intervenes.  Otherwise it is whole.

For **gap-boundary verses** (start verse after a "Before" gap, end verse
before an "After" gap) the wholeness is resolved from the two sections of the MAM
introduction, in gh-pages/mam-intro/, that _GAP_WHOLENESS below names.  They record the
exact Hebrew words at which each missing section begins and ends.  The resolved values are
encoded in _GAP_WHOLENESS.

Verses in several versification traditions
------------------------------------------
INPUT follows no one versification tradition.  Most of its numbers name the same verse
in MAM as in BHS, but where the two traditions give a number to different verses,
INPUT's number is MAM's at one page and BHS's at another, as photographs of the codex
show; _INPUT_VTRAD_AT says which, for each such number.  OUTPUT gives each verse of
every ``de_text_range``, in the body and in the header's rows alike, in one of two
forms:

  [book, ch, v]   where every tradition of _VTRADS gives the number to the same
                  verse, so that this one triple is its number in each;
  {"vtrads": {"vtmam": [book, ch, v], "vtbhs": [book, ch, v],
              "vtsef": [book, ch, v]}}
                  where they give it to different verses: the verse INPUT means, by
                  its number in each tradition, named as MAM-simple names the
                  traditions.

Which numbers take the second form follows from MAM-basics' versification tables,
through ``py_misc/vtrad.py``'s ``renumbered``, rather than from _INPUT_VTRAD_AT: this
program stops at a number that the tables make contentious and _INPUT_VTRAD_AT does
not name, and at one that _INPUT_VTRAD_AT names and the tables do not, as it does at a
verse that a tradition splits into parts or leaves empty, since its wholeness would
need a decision.  Ben's words, 2026-12-09, on learning that near-Aleppo read the
index's numbers as MAM's, which at Jeremiah 31:35 they are not: "the index should
introduce a richer representation of verse, to be used only in "contentious" cases,
which can represent a verse in multiple "vtrads" (versification traditions)."

The traditions sit under the one key "vtrads", rather than being the object's keys,
so that a reader that takes every verse for a triple fails at the object, however
many traditions it names: one that unpacked a verse into book, chapter and verse
would take the names of three traditions for them.

Usage
-----
    .venv/Scripts/python.exe py/main_ac_gen_index_flat_annotated.py [INPUT [OUTPUT]]

Defaults, as paths from this repository's root:
    INPUT  = aleppo/aleppo-wiki/index-flat-corrected.json
    OUTPUT = aleppo/index-flat-annotated.json

Both defaults were wrong until 2026-08-22, and in two different ways.  The Usage
block named ``../codex-index/aleppo/`` for each -- a sibling repo whose ``aleppo/``
directory became this repo's ``aleppo-wiki/`` in ``9025037`` (2026-03-28).  Of the
two, only DEFAULT_INPUT was really spelled that way in the code, so the input was as
dead as the four literals in ``aleppo-wiki/main_make_wikisource_page.py``, dead the
same way and since the same day.  DEFAULT_OUTPUT was already this repo's root, so
there the Usage block was simply describing something the code did not do.  This
paragraph predates 2026-09-04, when the Aleppo corpus moved from codex-index-aleppo
into this repository's ``aleppo/``, so where it says this repo, it means
codex-index-aleppo.
"""

import argparse
import json
import sys
from pathlib import Path

import ac_paths
from mb_cmn import bib_locales as tbn
from py_misc import vtrad

DEFAULT_INPUT = ac_paths.flat_index_corrected_path()
DEFAULT_OUTPUT = ac_paths.flat_index_annotated_path()

# Each number of INPUT's that the traditions of _VTRADS give to different verses, with
# the tradition whose number it is: the verse that holds the page's edge in
# archive.org's photographs of the codex (item aleppo-codex-tanakh-full-scan-images),
# as read on 2026-12-09, has that number in that tradition.
_INPUT_VTRAD_AT = {
    # Page 51r ends, and page 51v begins, inside the verse that begins with the
    # words "וכי ימצא איש", which MAM numbers 24:19 and BHS 24:20.
    ("1 Sam", 24, 19): tbn.VT_MAM,
    # Page 148r begins inside the verse that begins "כה אמר יהוה נתן שמש", which MAM
    # numbers 31:34 and BHS 31:35.
    ("Jer", 31, 35): tbn.VT_BHS,
}
# The traditions an annotated verse names wherever they give its number to different
# verses, the three in which MAM-simple publishes its files: MAM's, in which
# near-Aleppo numbers its verses; BHS's, whose number INPUT gives at page 148r; and
# Sefaria's, which Ben added on 2026-12-09, answering "1b" to the question "Should
# the index's richer verses also give Sefaria's numbering, beside MAM's and BHS's?".
# Their names are MAM-simple's, as its versification-tradition values give them.
_VTRADS = (tbn.VT_MAM, tbn.VT_BHS, tbn.VT_SEF)
# Each book as the index names it, in the index's order, with its bk39 id.
_BK39_OF_INDEX_BOOK = {
    "Deut": tbn.BK_DEUTER,
    "Josh": tbn.BK_JOSHUA,
    "Judg": tbn.BK_JUDGES,
    "1 Sam": tbn.BK_FST_SAM,
    "2 Sam": tbn.BK_SND_SAM,
    "1 Kgs": tbn.BK_FST_KGS,
    "2 Kgs": tbn.BK_SND_KGS,
    "Isa": tbn.BK_ISAIAH,
    "Jer": tbn.BK_JEREM,
    "Ezek": tbn.BK_EZEKIEL,
    "Hos": tbn.BK_HOSHEA,
    "Joel": tbn.BK_JOEL,
    "Amos": tbn.BK_AMOS,
    "Mic": tbn.BK_MIKHAH,
    "Nah": tbn.BK_NAXUM,
    "Hab": tbn.BK_XABA,
    "Zeph": tbn.BK_TSEF,
    "Zech": tbn.BK_ZEKHAR,
    "Mal": tbn.BK_MALAKHI,
    "1 Chron": tbn.BK_FST_CHR,
    "2 Chron": tbn.BK_SND_CHR,
    "Ps": tbn.BK_PSALMS,
    "Job": tbn.BK_JOB,
    "Prov": tbn.BK_PROV,
    "Ruth": tbn.BK_RUTH,
    "Song": tbn.BK_SONG,
}

# ---------------------------------------------------------------------------
# Gap-boundary wholeness table
#
# Each entry maps (leaf, "start"|"end") to True (whole) or False (partial).
#
# Sources:
#   * gh-pages/mam-intro/ch3.html#foundations      — Torah gaps
#   * gh-pages/mam-intro/ch4.html#missing-places   — Nakh gaps
#   * gh-pages/aleppo/index.html                   — mgketer's ranges in Jeremiah 32
# ---------------------------------------------------------------------------
_GAP_WHOLENESS = {
    # Torah — the codex begins mid-Deut 28:17 ("וּמִשְׁאַרְתֶּֽךָ")
    ("1r", "start"): False,
    # Kings — gap begins mid-2 Kgs 14:21 ("אֶת־עֲזַרְיָ֔ה וְה֕וּא...")
    ("99v", "end"): False,
    # Kings — gap ends mid-2 Kgs 18:13 ("...וּבְאַרְבַּע֩ עֶשְׂרֵ֨ה שָׁנָ֜ה")
    ("100r", "start"): False,
    # Jeremiah — gap begins at end of Jer 29:9 ("יְהֹוָֽה׃...")
    ("147v", "end"): False,
    # Jeremiah — the missing section ends mid-verse (opening words of the
    # "sun for light by day" verse, "...כֹּ֣ה ׀ אָמַ֣ר יְהֹוָ֗ה נֹתֵ֥ן",
    # cited as 31:34 in gh-pages, as MAM numbers it; BHS numbers it 31:35, as INPUT
    # does here); 148r begins with the remainder of that verse
    ("148r", "start"): False,
    # Jeremiah — the missing section (per mgketer, 32:14–19) begins mid-verse
    ("148r", "end"): False,
    # Jeremiah — the missing section (per mgketer, 32:14–19) ends mid-verse
    ("148v", "start"): False,
    # Amos — gap begins at Amos 8:13; Amos 8:12 is therefore whole on 197v
    ("197v", "end"): True,
    # Micah — gap ends mid-Mic 5:1 ("...וּמוֹצָאֹתָ֥יו מִקֶּ֖דֶם")
    ("198r", "start"): False,
    # Zephaniah — gap begins mid-Zeph 3:20 ("הָאָ֔רֶץ בְּשׁוּבִ֧י...")
    ("201v", "end"): False,
    # Zechariah — gap ends mid-Zech 9:17 ("...וּמַה־יׇּפְי֑וֹ דָּגָן֙")
    ("202r", "start"): False,
    # Psalms — gap begins at Ps 15:1; Ps 14:7 is therefore whole on 243v
    ("243v", "end"): True,
    # Psalms — gap ends at end of Ps 25:1; Ps 25:2 begins fresh and whole
    ("244r", "start"): True,
    # Song of Songs — codex ends mid-Song 3:11 ("בְּנ֥וֹת צִיּ֖וֹן" survives;
    # "בַּמֶּ֣לֶךְ שְׁלֹמֹ֑ה" onwards is missing)
    ("294v", "end"): False,
}


def _has_before_gap(rec):
    g = rec.get("de_gap")
    return g == "Before" or (isinstance(g, list) and "Before" in g)


def _has_after_gap(rec):
    g = rec.get("de_gap")
    return g == "After" or (isinstance(g, list) and "After" in g)


def _start_verse(rec):
    return rec["de_text_range"][0]


def _end_verse(rec):
    return rec["de_text_range"][1]


def annotate(records):
    """Return a new list of records with de_start_whole / de_end_whole added."""
    out = []
    n = len(records)

    for i, rec in enumerate(records):
        leaf = rec["de_leaf"]
        new_rec = dict(rec)

        # --- de_start_whole ---
        if _has_before_gap(rec):
            new_rec["de_start_whole"] = _GAP_WHOLENESS.get((leaf, "start"))
        elif i == 0:
            # First record, no before-gap — treat as whole (codex started here)
            new_rec["de_start_whole"] = True
        else:
            prev = records[i - 1]
            if _end_verse(prev) == _start_verse(rec):
                new_rec["de_start_whole"] = False  # verse spans the page turn
            else:
                new_rec["de_start_whole"] = True

        # --- de_end_whole ---
        if _has_after_gap(rec):
            new_rec["de_end_whole"] = _GAP_WHOLENESS.get((leaf, "end"))
        elif i == n - 1:
            # Last record, no after-gap — treat as whole
            new_rec["de_end_whole"] = True
        else:
            nxt = records[i + 1]
            if _end_verse(rec) == _start_verse(nxt):
                new_rec["de_end_whole"] = False  # verse spans the page turn
            else:
                new_rec["de_end_whole"] = True

        out.append(new_rec)

    return out


def _with_vtrads(rec):
    """A copy of page record ``rec`` whose ``de_text_range`` gives each of its two
    verses as ``_verse_in_vtrads`` does."""
    text_range = rec["de_text_range"]
    if not (isinstance(text_range, list) and len(text_range) == 2):
        raise ValueError(f"{rec['de_leaf']}: de_text_range is not two verses")
    return {**rec, "de_text_range": [_verse_in_vtrads(v) for v in text_range]}


def _verse_in_vtrads(verse):
    """``verse``, an INPUT verse [book, ch, v], as OUTPUT gives it: unchanged where
    every tradition of ``_VTRADS`` gives its number to the same verse, and otherwise
    as an object whose one key, "vtrads", holds the number in each tradition, keyed
    by the tradition's name, of the verse that ``_INPUT_VTRAD_AT`` says INPUT means."""
    if not (isinstance(verse, list) and len(verse) == 3):
        raise ValueError(f"an INPUT verse is not [book, ch, v]: {verse!r}")
    book, chnu, vrnu = verse
    if book not in _BK39_OF_INDEX_BOOK:
        raise ValueError(f"INPUT names a book _BK39_OF_INDEX_BOOK lacks: {book!r}")
    bk39id = _BK39_OF_INDEX_BOOK[book]
    input_vtrad = _INPUT_VTRAD_AT.get(tuple(verse))
    if _numbers_alike(bk39id, chnu, vrnu):
        if input_vtrad is not None:
            raise ValueError(
                f"_INPUT_VTRAD_AT names {verse!r}, which every tradition of _VTRADS"
                " gives to the same verse"
            )
        return verse
    if input_vtrad is None:
        raise ValueError(
            f"the traditions of _VTRADS give {verse!r} to different verses, and"
            " _INPUT_VTRAD_AT does not say which of them INPUT means"
        )
    bcvt = tbn.mk_bcvtxxx(bk39id, chnu, vrnu, input_vtrad)
    numbered = {}
    for vt in _VTRADS:
        other = vtrad.renumbered(bcvt, vt)
        numbered[vt] = [book, tbn.bcvt_get_chnu(other), tbn.bcvt_get_vrnu(other)]
    return {"vtrads": numbered}


def _numbers_alike(bk39id, chnu, vrnu):
    """Whether every tradition of ``_VTRADS`` gives the number chnu:vrnu of book
    ``bk39id`` to the same verse, read from each tradition into each."""
    for from_vtrad in _VTRADS:
        bcvt = tbn.mk_bcvtxxx(bk39id, chnu, vrnu, from_vtrad)
        for to_vtrad in _VTRADS:
            other = vtrad.renumbered(bcvt, to_vtrad)
            if (tbn.bcvt_get_chnu(other), tbn.bcvt_get_vrnu(other)) != (chnu, vrnu):
                return False
    return True


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "in_path",
        nargs="?",
        type=Path,
        default=DEFAULT_INPUT,
        metavar="INPUT",
        help="the corrected flat index to read (default: %(default)s)",
    )
    parser.add_argument(
        "out_path",
        nargs="?",
        type=Path,
        default=DEFAULT_OUTPUT,
        metavar="OUTPUT",
        help="where to write the annotated flat index (default: %(default)s)",
    )
    return parser


def almost_main(argv: list[str]) -> None:
    """Annotate INPUT's page records and write the result to OUTPUT.

    ``main_0_mega.py`` calls this with an explicit ``argv``, since it runs its steps
    in one process and blanks ``sys.argv`` while they run.
    """
    args = _build_parser().parse_args(argv)
    in_path = args.in_path
    out_path = args.out_path

    data = json.loads(in_path.read_text(encoding="utf-8"))
    header = data["header"]
    for key in ("rows_sans_url", "rows_with_gap"):
        header[key] = [_with_vtrads(rec) for rec in header[key]]
    data["body"] = [_with_vtrads(rec) for rec in annotate(data["body"])]

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="",
    )
    print(f"Wrote {out_path}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    almost_main(sys.argv[1:])


if __name__ == "__main__":
    main()
