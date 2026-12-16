"""Run the locator and the mark reader over a sample, and check them against the first pilot.

A sample directory lives in MAM-private, under ``shadow/Sheva-dagesh-sidecar/``, since it
holds crops of the editions. ``run`` reads its ``sample.json`` and writes ``results.json``,
the review sheets (``sheets/sheet-NN.png``) and their listing (``sheets/listing.md``).

``check_first_pilot`` is the differential check: it runs the tools on the first
pilot's 24 words (``print-pilot-2026-12-15``) and compares them with the two agents' boxes
and Claude's answers there, which Ben settled for Numbers 10:36 in Koren on 2026-12-15:
"1A: Koren prints a ḥataf pataḥ."  # prose-ok: verbatim Ben quotation
It fails on a definite wrong answer: a word placed outside either agent's box without a
flag, or a mark read as a form other than Claude's.
A flag (a flagged word, or a mark read as "unreadable") is counted but allowed, since the
confirming agent looks at every flag.
"""

import datetime
import json
import time

from mb_cmn import new_york_time
from mb_cmn import paths
from scan_pages import editions
from sd_editions import mark_reader
from sd_editions import sheets
from sd_editions import word_locator

FIRST_PILOT = "print-pilot-2026-12-15"
SHORT = {
    editions.KOREN: "koren",
    editions.SIMANIM_TANAKH: "simtan",
    editions.SIMANIM_TIQQUN: "simtiq",
}


def sidecar_shadow():
    """MAM-private's shadow folder for the Sheva-dagesh sidecar, which this tool requires."""
    private = paths.require_sibling("MAM-private", paths.sibling_repo("MAM-private"))
    return paths.require_sibling(
        "MAM-private", private / "shadow" / "Sheva-dagesh-sidecar"
    )


def now_ny():
    return datetime.datetime.now(new_york_time.NEW_YORK).isoformat(timespec="seconds")


def _page_of(word, edition):
    target = (word["chapter"], word["verse"], word["atom_in_verse"])
    holding = [
        p
        for p in word["pages"][edition]
        if tuple(p["start"]) <= target <= tuple(p["stop"])
    ]
    if not holding:
        raise ValueError(f"{word['id']} {edition}: no page holds the word")
    return holding[0]


def locate_and_read(words, make_tiles):
    """Locate and read every word in every edition it lists, page by page.

    Returns (results, pages, tiles), tiles being (label, image, listing row) triples.
    """
    tasks = {}
    for word in words:
        for edition in word["read"]:
            page = _page_of(word, edition)
            key = edition, page["page"], page.get("rotation_clockwise", 0)
            tasks.setdefault(key, []).append(word)
    texts = word_locator.Texts()
    results, pages, tiles = [], [], []
    for (edition, page, rotation), page_words in sorted(tasks.items()):
        found, model = word_locator.locate_page(texts, edition, page, rotation)
        t0 = time.perf_counter()
        for word in page_words:
            place = found.get(
                (word["book"], word["chapter"], word["verse"], word["atom_in_verse"])
            )
            row = {"id": word["id"], "edition": edition, "page": page}
            results.append(row)
            if place is None:
                row["located"] = False
                continue
            row.update(
                located=True,
                line=place["line"],
                box=place["box"],
                flags=place["flags"],
                sites=[],
            )
            for site in word["sites"]:
                if edition == editions.KOREN and site["mark"] != mark_reader.SHEWA:
                    continue
                read = mark_reader.read_site(model, edition, place, site)
                row["sites"].append(
                    {
                        "letter_number": site["letter_number"],
                        "mark": site["mark"],
                        **read,
                    }
                )
                if make_tiles:
                    n = len(tiles) + 1
                    label = f"T{n:03d} {word['id']} {SHORT[edition]} L{site['letter_number']}"
                    listing = {
                        "tile": f"T{n:03d}",
                        "id": word["id"],
                        "edition": edition,
                        "page": page,
                        "line": place["line"],
                        "verse": f"{word['book']} {word['chapter']}:{word['verse']}",
                        "word": word["word"],
                        "letter": f"{site['letter_number']} ({site['letter']})",
                        "mark": site["mark"],
                        "edition_has": read["edition_has"],
                        "measure": read["measure"],
                        "flags": place["flags"],
                    }
                    tiles.append(
                        (label, sheets.tile(model, place, read, label), listing)
                    )
        model.pop("gray")
        model.update(
            edition=edition,
            page=page,
            rotation_clockwise=rotation,
            seconds_reading=round(time.perf_counter() - t0, 2),
            # Ben's answer to session 257's decision 257-2, 2026-12-15: "257-2: A (your
            # recommendation)": record every word placed on a page, not only the sample's.
            words=[
                {"atom": [bkid, c, v, p], **{k: w[k] for k in ("line", "box", "flags")}}
                for (bkid, c, v, p), w in found.items()
            ],
        )
        pages.append(model)
    return results, pages, tiles


def _write_sheets(out_dir, tiles):
    sheet_dir = out_dir / "sheets"
    sheet_dir.mkdir(exist_ok=True)
    listing = {t[2]["tile"]: t[2] for t in tiles}
    lines = [
        "# Review sheets: listing",
        "",
        "Each tile is a located word at the scan's own resolution. The red bar above a tile",
        "marks the site's letter as the locator placed it; a cyan frame surrounds each mark",
        "the reader measured. Areas are in pixels at the scan's resolution.",
        "",
    ]
    for k, (sheet, labels) in enumerate(sheets.pack([(t[0], t[1]) for t in tiles]), 1):
        name = f"sheet-{k:02d}.png"
        sheet.save(sheet_dir / name)
        lines += [f"## {name}", ""]
        for label in labels:
            row = listing[label.split()[0]]
            flags = "; ".join(row["flags"]) or "none"
            lines.append(
                f"- {row['tile']}: {row['id']}, {row['edition']}, {row['page']} line {row['line']},"
                f" {row['verse']}, {row['word']}, letter {row['letter']}, {row['mark']}:"
                f" read {row['edition_has']} ({row['measure']}); locator flags: {flags}"
            )
        lines.append("")
    (sheet_dir / "listing.md").write_text(
        "\n".join(lines), encoding="utf-8", newline="\n"
    )


def run(out_dir, make_tiles=True):
    """Run the tools on ``out_dir/sample.json``; write results.json and the review sheets."""
    sample = json.loads((out_dir / "sample.json").read_text(encoding="utf-8"))
    started, t0 = now_ny(), time.perf_counter()
    results, pages, tiles = locate_and_read(sample["words"], make_tiles)
    seconds = round(time.perf_counter() - t0, 1)
    if make_tiles:
        _write_sheets(out_dir, tiles)
    with open(out_dir / "page-words.jsonl", "w", encoding="utf-8", newline="\n") as out:
        for page in pages:
            keys = ("edition", "page", "rotation_clockwise", "column", "lines", "atoms")
            record = {k: page[k] for k in keys} | {"words": page.pop("words")}
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
    doc = {
        "started": started,
        "finished": now_ny(),
        "seconds": seconds,
        "seconds_with_sheets": round(time.perf_counter() - t0, 1),
        "words": len(sample["words"]),
        "word_editions": len(results),
        "pages": pages,
        "results": results,
    }
    (out_dir / "results.json").write_text(
        json.dumps(doc, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    return doc


def check_first_pilot():
    """Compare the tools with the first pilot's agents; return (report lines, failures)."""
    pilot = sidecar_shadow() / FIRST_PILOT
    sample = json.loads((pilot / "sample.json").read_text(encoding="utf-8"))
    claude, codex = (
        {
            (r["id"], r["edition"]): r
            for r in json.loads((pilot / name).read_text(encoding="utf-8"))["readings"]
        }
        for name in ("readings-claude.json", "readings-codex.json")
    )
    results, _, _ = locate_and_read(sample["words"], make_tiles=False)
    if {(r["id"], r["edition"]) for r in results} != set(claude) or set(claude) != set(
        codex
    ):
        raise ValueError(
            "the first pilot's words and its two agents' answer files disagree"
        )
    lines, failures = [], 0
    counts = {
        "words": 0,
        "placed": 0,
        "flagged_misplaced": 0,
        "marks": 0,
        "agree": 0,
        "flags": 0,
    }
    for row in results:
        agents = claude[row["id"], row["edition"]], codex[row["id"], row["edition"]]
        counts["words"] += 1
        where = f"{row['id']} {row['edition']}"
        if not row["located"]:
            failures += 1
            lines.append(f"FAIL {where}: not placed")
            continue
        x = (row["box"][0] + row["box"][2]) / 2
        y = (row["box"][1] + row["box"][3]) / 2
        inside = all(
            b[0] <= x <= b[2] and b[1] <= y <= b[3] for b in (a["box"] for a in agents)
        )
        if inside:
            counts["placed"] += 1
        elif row["flags"]:
            counts["flagged_misplaced"] += 1
            lines.append(
                f"flag {where}: misplaced, flagged ({'; '.join(row['flags'])})"
            )
        else:
            failures += 1
            lines.append(f"FAIL {where}: misplaced without a flag")
        # The first pilot's records, of 2026-12-15, keep the key of their date, "printed".
        claude_read = {s["letter_number"]: s["printed"] for s in agents[0]["sites"]}
        for site in row["sites"]:
            counts["marks"] += 1
            expected = claude_read[site["letter_number"]]
            if site["edition_has"] == expected:
                counts["agree"] += 1
            elif site["edition_has"] == "unreadable":
                counts["flags"] += 1
                lines.append(
                    f"flag {where} letter {site['letter_number']}: unreadable ({site['measure']});"
                    f" Claude read {expected}"
                )
            else:
                failures += 1
                lines.append(
                    f"FAIL {where} letter {site['letter_number']}: read {site['edition_has']}"
                    f" ({site['measure']}); Claude read {expected}"
                )
    lines.insert(
        0,
        f"{counts['placed']} of {counts['words']} word-editions placed inside both agents' boxes,"
        f" {counts['flagged_misplaced']} misplaced but flagged; {counts['agree']} of"
        f" {counts['marks']} marks read as Claude read them, {counts['flags']} flagged unreadable;"
        f" {failures} definite wrong answers",
    )
    return lines, failures


def sample_dir(name):
    """A sample's directory in MAM-private's sidecar shadow; it must already exist."""
    out = sidecar_shadow() / name
    if not out.is_dir():
        raise FileNotFoundError(f"no sample directory {out}")
    return out


def first_pilot_words():
    """(book, chapter, verse, atom) of the first pilot's 24 words."""
    sample = json.loads(
        (sidecar_shadow() / FIRST_PILOT / "sample.json").read_text(encoding="utf-8")
    )
    return {
        (w["book"], w["chapter"], w["verse"], w["atom_in_verse"])
        for w in sample["words"]
    }
