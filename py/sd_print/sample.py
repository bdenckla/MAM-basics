"""The sidecar's entries as print sites, and a stratified random sample of them.

A site is a letter of an entry's atom whose shewa or dot the sidecar marks otherwise than
the rules in ``phonetic_mam.sds.apply_rules`` would: a vocal shewa the rules call resting,
or the reverse; a dagesh ḥazaq the rules call qal or none, or the reverse. An entry's kind
is its sites' kind, with the dot's letter class (vav, begadkefat, or he or alef), or
"mixed" when its sites differ in kind.

A sample is blind: ``sample.json`` says what to read and where, without the sidecar's
answers, which go to ``key.json``. Koren is read only at a shewa, since it prints one size
of dagesh.
"""

import json
import random
from collections import Counter

from mb_cmn import paths
from phonetic_mam import sds
from scan_pages import editions
from sd_print import word_locator

LETTER_NAMES = {
    "\N{HEBREW LETTER ALEF}": "alef",
    "\N{HEBREW LETTER BET}": "bet",
    "\N{HEBREW LETTER GIMEL}": "gimel",
    "\N{HEBREW LETTER DALET}": "dalet",
    "\N{HEBREW LETTER HE}": "he",
    "\N{HEBREW LETTER VAV}": "vav",
    "\N{HEBREW LETTER ZAYIN}": "zayin",
    "\N{HEBREW LETTER HET}": "het",
    "\N{HEBREW LETTER TET}": "tet",
    "\N{HEBREW LETTER YOD}": "yod",
    "\N{HEBREW LETTER FINAL KAF}": "final kaf",
    "\N{HEBREW LETTER KAF}": "kaf",
    "\N{HEBREW LETTER LAMED}": "lamed",
    "\N{HEBREW LETTER FINAL MEM}": "final mem",
    "\N{HEBREW LETTER MEM}": "mem",
    "\N{HEBREW LETTER FINAL NUN}": "final nun",
    "\N{HEBREW LETTER NUN}": "nun",
    "\N{HEBREW LETTER SAMEKH}": "samekh",
    "\N{HEBREW LETTER AYIN}": "ayin",
    "\N{HEBREW LETTER FINAL PE}": "final pe",
    "\N{HEBREW LETTER PE}": "pe",
    "\N{HEBREW LETTER FINAL TSADI}": "final tsadi",
    "\N{HEBREW LETTER TSADI}": "tsadi",
    "\N{HEBREW LETTER QOF}": "qof",
    "\N{HEBREW LETTER RESH}": "resh",
    "\N{HEBREW LETTER SHIN}": "shin",
    "\N{HEBREW LETTER TAV}": "tav",
}


def _letter_class(letter):
    if letter == sds.VAV:
        return "vav"
    if letter in sds.BGDKPT:
        return "begadkefat"
    if letter in sds.HE_ALEF:
        return "he or alef"
    raise ValueError(f"no letter class for a sidecar dot on {LETTER_NAMES[letter]}")


def entry_sites(form):
    """Return the entry's sites as (letter number from 1, letter, mark, kind)."""
    predicted = sds.clusters(sds.apply_rules(sds.fold(form)))
    sites, number = [], 0
    for actual, expected in zip(sds.clusters(form), predicted, strict=True):
        if not sds.is_letter(actual[0]):
            continue
        number += 1
        if (sds.SHEVA_NA in actual) != (sds.SHEVA_NA in expected):
            kind = (
                "shewa vocal, rules resting"
                if sds.SHEVA_NA in actual
                else "shewa resting, rules vocal"
            )
            sites.append((number, actual[0], "shewa", kind))
        if (sds.DAGESH_XAZAQ in actual) != (sds.DAGESH_XAZAQ in expected):
            base = (
                "dot hazaq, rules qal or none"
                if sds.DAGESH_XAZAQ in actual
                else "dot qal or none, rules hazaq"
            )
            sites.append(
                (number, actual[0], "dot", f"{base} [{_letter_class(actual[0])}]")
            )
    if not sites:
        raise ValueError(f"sidecar entry with no site: {form!r}")
    return sites


def entry_kind(sites):
    kinds = {kind for *_, kind in sites}
    return kinds.pop() if len(kinds) == 1 else "mixed"


def sidecar_entries():
    """Every entry of MAM-basics' Sheva-dagesh-sidecar, in file order."""
    rows = []
    for path in sorted((paths.repo_root() / "Sheva-dagesh-sidecar").glob("*.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        for item in doc["book39s"]:
            for e in item["entries"]:
                sites = entry_sites(e["form"])
                rows.append(
                    {
                        "book": item["book"],
                        "chapter": e["chapter"],
                        "verse": e["verse"],
                        "path": e["path"],
                        "offset": e["offset"],
                        "form": e["form"],
                        "sites": sites,
                        "kind": entry_kind(sites),
                    }
                )
    return rows


def _pages(texts, edition, bkid, position):
    """The page records of an edition that hold an atom, in the sample's form."""
    index = texts.index(edition)
    if edition == editions.SIMANIM_TIQQUN:
        return [
            {
                "page": leaf["page"],
                "section": occ["section"],
                "occurrence": occ["occurrence"],
                "rotation_clockwise": leaf.get("rotation_clockwise", 0),
                "start": leaf["start"],
                "stop": leaf["stop"],
            }
            for occ in index["tiqqun"]["occurrences"]
            if occ["bkid"] == bkid and "strand" not in occ
            for leaf in occ["pages"]
            if tuple(leaf["start"]) <= position <= tuple(leaf["stop"])
        ]
    covered = {book for segment in index["segments"] for book in segment["bkids"]}
    if bkid not in covered:
        return []
    return [
        {
            "page": rec["page"],
            "start": [rec["startc"], rec["startv"], rec["startp"]],
            "stop": [rec["stopc"], rec["stopv"], rec["stopp"]],
            "printed_page": rec.get("printed_page"),
        }
        for rec in index["recs"]
        if rec["bkid"] == bkid
        and (rec["startc"], rec["startv"], rec["startp"])
        <= position
        <= (rec["stopc"], rec["stopv"], rec["stopp"])
    ]


TWICE = "its letters are two or more of its verse's atoms"
ABSENT = "its letters are none of its verse's atoms, as where it spells a ketiv"


def atom_number(texts, row):
    """Return (the entry's atom in its verse, from 1, or None; why it is None)."""
    letters = "".join(ch for ch in row["form"] if sds.is_letter(ch))
    pairs = texts.links(row["book"])[row["chapter"], row["verse"]]
    hits = [k for k, (atom, _) in enumerate(pairs, 1) if atom == letters]
    if len(hits) == 1:
        return hits[0], None
    return None, TWICE if hits else ABSENT


def plan(population, total, floor):
    """Allocate ``total`` words among kinds: ``floor`` each at least, the rest proportionally."""
    counts = Counter(row["kind"] for row in population)
    alloc = {k: min(n, floor) for k, n in counts.items()}
    left = total - sum(alloc.values())
    spare = {k: n - alloc[k] for k, n in counts.items()}
    pool = sum(spare.values())
    shares = {k: left * s / pool for k, s in spare.items()}
    for k in counts:
        alloc[k] += int(shares[k])
    order = sorted(counts, key=lambda k: shares[k] - int(shares[k]), reverse=True)
    for k in order[: total - sum(alloc.values())]:
        alloc[k] += 1
    return dict(sorted(alloc.items())), dict(sorted(counts.items()))


def draw(total, floor, seed, exclude):
    """Return (sample, key, census) for a stratified random sample of the sidecar's entries.

    ``exclude`` holds (book, chapter, verse, atom) of words already read.
    """
    texts = word_locator.Texts()
    rows = sidecar_entries()
    census = {
        "entries": len(rows),
        "kinds": dict(sorted(Counter(r["kind"] for r in rows).items())),
    }
    population, left_out, read_before = [], {TWICE: [], ABSENT: []}, 0
    for row in rows:
        row["atom"], why = atom_number(texts, row)
        if why:
            left_out[why].append(row)
        elif (row["book"], row["chapter"], row["verse"], row["atom"]) in exclude:
            read_before += 1
        else:
            population.append(row)
    if read_before != len(exclude):
        raise ValueError(f"{len(exclude)} words to exclude, {read_before} found")
    census["excluded_as_read_before"] = read_before
    census["left_out"] = {
        why: {
            "entries": len(rows_out),
            "by_kind": dict(sorted(Counter(r["kind"] for r in rows_out).items())),
            "examples": [
                f"{r['book']} {r['chapter']}:{r['verse']}" for r in rows_out[:5]
            ],
        }
        for why, rows_out in left_out.items()
    }
    alloc, counts = plan(population, total, floor)
    census["population_by_kind"] = counts
    census["sample_by_kind"] = alloc
    rng = random.Random(seed)
    chosen = []
    for kind, n in alloc.items():
        chosen.extend(rng.sample([r for r in population if r["kind"] == kind], n))
    rng.shuffle(chosen)
    sample, key = [], []
    for n, row in enumerate(chosen, 1):
        wid = f"W{n:03d}"
        position = (row["chapter"], row["verse"], row["atom"])
        pages = {
            ed: _pages(texts, ed, row["book"], position) for ed in word_locator.EDITIONS
        }
        has_shewa = any(mark == "shewa" for _, _, mark, _ in row["sites"])
        read = [
            ed
            for ed in word_locator.EDITIONS
            if pages[ed] and (ed != editions.KOREN or has_shewa)
        ]
        sample.append(
            {
                "id": wid,
                "book": row["book"],
                "chapter": row["chapter"],
                "verse": row["verse"],
                "atom_in_verse": row["atom"],
                "word": sds.fold(row["form"]),
                "sites": [
                    {"letter_number": k, "letter": LETTER_NAMES[letter], "mark": mark}
                    for k, letter, mark, _ in row["sites"]
                ],
                "read": read,
                "pages": pages,
            }
        )
        key.append(
            {
                "id": wid,
                "kind": row["kind"],
                "sidecar_form": row["form"],
                "sites": [
                    {"letter_number": k, "mark": mark, "kind": kind}
                    for k, _, mark, kind in row["sites"]
                ],
                "path": row["path"],
                "offset": row["offset"],
            }
        )
    census["words"] = len(sample)
    census["words_per_edition"] = {
        ed: sum(ed in w["read"] for w in sample) for ed in word_locator.EDITIONS
    }
    return sample, key, census
