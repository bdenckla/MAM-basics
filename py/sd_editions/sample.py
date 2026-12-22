"""The sidecar's entries as sites to read in the editions, and a stratified random sample of them.

A site is a letter of an entry's atom whose shewa or dot the sidecar marks otherwise than
the rules in ``phonetic_mam.sds.apply_rules`` would: a vocal shewa the rules call resting,
or the reverse; a dagesh ḥazaq in bet, gimel, dalet, kaf, pe or tav that the rules call
qal, or the reverse. A dot that the sidecar marks otherwise in a vav, he or alef is no
site, since such a dot is never a dagesh qal (``entry_sites``). An entry's kind is its
sites' kind, or "mixed" when its sites differ in kind.

A sample is blind: ``sample.json`` says what to read and where, without the sidecar's
answers, which go to ``key.json``. Koren is read only at a shewa, since it has one size
of dagesh.

An entry's atom is numbered by its address (``atom_number``). Session 258 numbered it by
its letters, and so left out the 382 entries whose letters were two or more of their
verse's atoms or none of them; ``draw_left_out`` samples those to check the new numbering.

``population`` takes, instead of a sample, every entry and every letter of MAM's text that
has a varika, for the full check. Ben's decision 263-1 B of 2026-12-16 made a shewa on a
letter with a varika vocal by SDS's rules, which removed the entries whose only site was
such a shewa; Ben wants the editions' marks there too, as evidence for any loosening of
that rule, so each such letter is a site of the kind ``VARIKA_KIND``.
"""

import json
import random
from collections import Counter
from collections import defaultdict

from mb_cmn import bib_locales
from mb_cmn import paths
from mb_cmn import template_names
from phonetic_mam import sds
from scan_pages import editions
from sd_editions import word_locator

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


def _is_dot_site(letter):
    """Whether a dot the sidecar marks otherwise than the rules is a site.

    It is in bet, gimel, dalet, kaf, pe or tav, whose dot is a dagesh qal or a dagesh ḥazaq.
    It is not in a vav, whose dot is a shuruq dot or a dagesh ḥazaq, nor in a he or alef,
    whose dot is a mappiq or a dagesh ḥazaq: a dagesh qal stands only in the six letters, so
    no edition's mark there can be compared as qal or ḥazaq. Ben's message of 2026-12-18:
    "there's no such thing as dagesh qal on a vav, because there's no such thing as a
    dagesh qal on a non BGDKFT letter!", and his decision 306-1 A, which took every such
    dot out of the full check's comparison. A dot on any other letter raises, since SDS's
    rules make every such dot a dagesh ḥazaq.
    """
    if letter in sds.BGDKPT:
        return True
    if letter == sds.VAV or letter in sds.HE_ALEF:
        return False
    raise ValueError(f"a sidecar dot unlike the rules' on {LETTER_NAMES[letter]}")


def entry_sites(form):
    """Return the entry's sites as (letter number from 1, letter, mark, kind).

    An entry whose only departures from the rules are dots that are no site
    (``_is_dot_site``) has no site, and the list is empty.
    """
    predicted = sds.clusters(sds.apply_rules(sds.fold(form)))
    sites, departures, number = [], 0, 0
    for actual, expected in zip(sds.clusters(form), predicted, strict=True):
        if not sds.is_letter(actual[0]):
            continue
        number += 1
        if (sds.SHEVA_NA in actual) != (sds.SHEVA_NA in expected):
            departures += 1
            kind = (
                "shewa vocal, rules resting"
                if sds.SHEVA_NA in actual
                else "shewa resting, rules vocal"
            )
            sites.append((number, actual[0], "shewa", kind))
        if (sds.DAGESH_XAZAQ in actual) != (sds.DAGESH_XAZAQ in expected):
            departures += 1
            if not _is_dot_site(actual[0]):
                continue
            kind = (
                "dot hazaq, rules qal or none [begadkefat]"
                if sds.DAGESH_XAZAQ in actual
                else "dot qal or none, rules hazaq [begadkefat]"
            )
            sites.append((number, actual[0], "dot", kind))
    if not departures:
        raise ValueError(f"sidecar entry with no departure from the rules: {form!r}")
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
                if not sites:
                    continue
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
UNMATCHED = (
    "its verse's atoms in SDS's order are not the index's, and its letters do not tell"
    " which of the index's atoms it is"
)
# SDS's source templates whose text parameters are alternatives at one position of the
# verse, such as a dual cantillation's two forms; SDS reads each as a branch.
_ALTERNATIVES = frozenset(
    name for name, keys in sds._SOURCE_TEXT_FIELDS.items() if len(keys) > 1
)


def _letters(text):
    return "".join(ch for ch in text if sds.is_letter(ch))


def letters_alone(texts, row):
    """Session 258's numbering, by letters alone: return (atom from 1 or None, why None)."""
    index_atoms = [
        atom for atom, _ in texts.links(row["book"])[row["chapter"], row["verse"]]
    ]
    hits = [k for k, atom in enumerate(index_atoms, 1) if atom == _letters(row["form"])]
    if len(hits) == 1:
        return hits[0], None
    return None, TWICE if hits else ABSENT


def _place(source, path, offset):
    """An address with each alternative's parameter key replaced by "*", in text order."""
    node, place, k = source, [], 0
    while k < len(path):
        if (
            path[k] == "tmpl_params"
            and isinstance(node, dict)
            and node["tmpl_name"] in _ALTERNATIVES
        ):
            node = node["tmpl_params"][path[k + 1]]
            place += [(True, "tmpl_params"), (True, "*")]
            k += 2
            continue
        node = node[path[k]]
        place.append((isinstance(path[k], str), path[k]))
        k += 1
    return tuple(place), offset


def _trivial_qere(source, row, index_atom):
    """Check an entry that spells a trivial qere whose index atom lacks its yod.

    The template ``template_names.TRIVIAL_QERE`` has MAM's ketiv letters with the qere's
    vowels in parameter 1, which the index's atoms take, and the full qere in parameter
    3. Koren and the Simanim Tanakh have parameter 1's form at Joshua 16:3, as session
    262 saw on 2026-12-16: the ketiv's letters with the qere's vowels. The sidecar has an
    entry at each parameter. So those editions' word is parameter 1's, and each site must
    stand before the qere's yod, the one letter that word lacks.
    """
    letters = _letters(row["form"])
    node = source
    for part in row["path"][:-2]:
        node = node[part]
    if not (
        isinstance(node, dict)
        and node["tmpl_name"] == template_names.TRIVIAL_QERE
        and row["path"][-2:] == ["tmpl_params", "3"]
        and letters == index_atom[:-1] + "\N{HEBREW LETTER YOD}" + index_atom[-1]
        and all(number < len(letters) - 1 for number, *_ in row["sites"])
    ):
        raise ValueError(
            f"{row['book']} {row['chapter']}:{row['verse']} path {row['path']}:"
            f" the entry's letters {letters} are not the index's {index_atom}"
        )


def atom_number(texts, row):
    """Return (the entry's atom in its verse, from 1, or None; why it is None).

    The entry's path and offset address its atom's first letter in the raw verse. Its
    number is that address's place among the verse's atoms as SDS finds them, in the
    order of the text, with alternatives at one position counted once. Where those
    places are not the index's atoms one for one, as in the Decalogue's verses with two
    cantillations, whose branches divide the text differently, the entry's letters tell
    which atom it is: when they are one of the index's atoms, or when the index has as
    many atoms with those letters as SDS has places.
    """
    source = texts.source_rows(row["book"])[row["chapter"], row["verse"]]
    found, _ = sds._source_atoms(source)
    places = defaultdict(set)
    for (path, offset), _fragments, text in found:
        places[_place(source, path, offset)].add(_letters(text))
    order = sorted(places)
    here = _place(source, row["path"], row["offset"])
    if here not in places:
        raise ValueError(
            f"{row['book']} {row['chapter']}:{row['verse']}: no atom starts at path"
            f" {row['path']} offset {row['offset']}"
        )
    index_atoms = [
        atom for atom, _ in texts.links(row["book"])[row["chapter"], row["verse"]]
    ]
    letters = _letters(row["form"])
    if len(order) == len(index_atoms) and all(
        atom in places[place] for atom, place in zip(index_atoms, order)
    ):
        number = order.index(here) + 1
    else:
        hits = [k for k, atom in enumerate(index_atoms, 1) if atom == letters]
        same = [place for place in order if letters in places[place]]
        if len(hits) == 1:
            number = hits[0]
        elif hits and len(hits) == len(same):
            number = hits[same.index(here)]
        else:
            return None, UNMATCHED
    if index_atoms[number - 1] != letters:
        _trivial_qere(source, row, index_atoms[number - 1])
    return number, None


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
    population, left_out, read_before = [], defaultdict(list), 0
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
        word, answers = _records(texts, f"W{n:03d}", row)
        sample.append(word)
        key.append(answers)
    census["words"] = len(sample)
    census["words_per_edition"] = {
        ed: sum(ed in w["read"] for w in sample) for ed in word_locator.EDITIONS
    }
    return sample, key, census


def _readable(pages, row):
    """The editions that read an entry: each with its page, Koren only at a shewa."""
    has_shewa = any(mark == "shewa" for _, _, mark, _ in row["sites"])
    return [
        ed
        for ed in word_locator.EDITIONS
        if pages[ed] and (ed != editions.KOREN or has_shewa)
    ]


def _records(texts, wid, row, read=None):
    """A drawn entry's records: what to read and where, and the sidecar's answers."""
    position = (row["chapter"], row["verse"], row["atom"])
    pages = {
        ed: _pages(texts, ed, row["book"], position) for ed in word_locator.EDITIONS
    }
    word = {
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
        "read": _readable(pages, row) if read is None else read,
        "pages": pages,
    }
    answers = {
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
    return word, answers


def draw_left_out(total, absent_share, seed):
    """Return (sample, key, census) for a sample of the entries that letters alone leave out.

    Session 258's tools numbered an entry's atom by its letters alone
    (``letters_alone``) and left out the entries whose letters are two or more of their
    verse's atoms (``TWICE``) or none of them (``ABSENT``). This draws about ``total``
    words, counted once for each edition: a third for each edition, each word read in
    that edition only, ``absent_share`` of each third from the ABSENT entries to be read
    in it, where there are as many, and the rest from the TWICE entries, at random
    within each, no entry twice. Each word's atom is numbered by ``atom_number``.
    """
    texts = word_locator.Texts()
    pools = defaultdict(list)
    for row in sidecar_entries():
        _, why = letters_alone(texts, row)
        if not why:
            continue
        row["atom"], unplaced = atom_number(texts, row)
        if unplaced:
            raise ValueError(
                f"{row['book']} {row['chapter']}:{row['verse']}: {unplaced}"
            )
        position = (row["chapter"], row["verse"], row["atom"])
        pages = {
            ed: _pages(texts, ed, row["book"], position) for ed in word_locator.EDITIONS
        }
        for ed in _readable(pages, row):
            pools[ed, why].append(row)
    rng = random.Random(seed)
    per_edition = total // len(word_locator.EDITIONS)
    chosen, taken, census = [], set(), {"population": {}, "sample": {}}
    for ed in word_locator.EDITIONS:
        n_absent = min(len(pools[ed, ABSENT]), round(absent_share * per_edition))
        for why, n in ((ABSENT, n_absent), (TWICE, per_edition - n_absent)):
            pool = [
                r
                for r in pools[ed, why]
                if (r["book"], r["chapter"], r["verse"], r["atom"]) not in taken
            ]
            census["population"][f"{ed}, {why}"] = len(pools[ed, why])
            census["sample"][f"{ed}, {why}"] = n
            for row in rng.sample(pool, n):
                taken.add((row["book"], row["chapter"], row["verse"], row["atom"]))
                chosen.append((ed, why, row))
    sample, key = [], []
    for n, (ed, why, row) in enumerate(chosen, 1):
        word, answers = _records(texts, f"L{n:03d}", row, read=[ed])
        sample.append(word)
        key.append(answers | {"left_out_as": why})
    census["words"] = len(sample)
    return sample, key, census


VARIKA_KIND = "shewa vocal by the varika rule"
# What the sidecar has at a site of each kind, or SDS's rules where the site's letter has a
# varika: "vocal" or "resting" at a shewa, "hazaq" or "qal" at a dot. A dot site is in bet,
# gimel, dalet, kaf, pe or tav (``_is_dot_site``), whose dot both the sidecar and the rules
# have, so a dot there that the sidecar does not mark as a dagesh xazaq is a dagesh qal.
_SIDECAR_HAS = {
    "shewa vocal, rules resting": "vocal",
    "shewa resting, rules vocal": "resting",
    VARIKA_KIND: "vocal",
    "dot hazaq, rules qal or none [begadkefat]": "hazaq",
    "dot qal or none, rules hazaq [begadkefat]": "qal",
}


def sidecar_has(kind):
    """What the sidecar, or SDS's varika rule, has at a site of this kind."""
    if kind not in _SIDECAR_HAS:
        raise ValueError(f"unknown kind of site {kind!r}")
    return _SIDECAR_HAS[kind]


def varika_letters(text):
    """The letters of an atom's text that have a varika, as (letter number from 1, letter)."""
    found, number = [], 0
    for cluster in sds.clusters(text):
        if not sds.is_letter(cluster[0]):
            continue
        number += 1
        if sds.VARIKA in cluster:
            if sds.SHEVA not in cluster:
                raise ValueError(f"a varika without a shewa in {text!r}")
            found.append((number, cluster[0]))
    return found


def _address(row):
    return row["book"], row["chapter"], row["verse"], tuple(row["path"]), row["offset"]


def _where(row):
    return (
        f"{row['book']} {row['chapter']}:{row['verse']} path {list(row['path'])}"
        f" offset {row['offset']}"
    )


def population(expected):
    """Return (words, key, census) for every sidecar entry and every letter with a varika.

    Every entry is a word, its atom numbered by ``atom_number``; the entries whose atoms
    cannot be numbered fail, each named. Every letter that has a varika, in MAM's atoms
    as SDS finds them (``sds._source_atoms``), is a site of the kind ``VARIKA_KIND``: where
    an entry has the atom's address, the site joins that entry's word; otherwise the atom
    is a word of its own. A verse whose template holds an atom in two stored parameters
    gives two atoms at one place, as it gives the sidecar two entries there, and each is
    a word. Words are numbered from E00001 in the order of the text.

    ``expected`` maps "entries" and "letters with a varika" to the counts the census must
    find; a count that differs fails.
    """
    texts = word_locator.Texts()
    rows = sidecar_entries()
    unnumbered = []
    for row in rows:
        row["atom"], why = atom_number(texts, row)
        if why:
            unnumbered.append(f"{_where(row)}: {why}")
    by_address = {_address(row): row for row in rows}
    if len(by_address) != len(rows):
        raise ValueError("two sidecar entries have one address")
    letters, joined, own = 0, [], []
    for book in bib_locales.ALL_BK39_IDS:
        for (chapter, verse), source in sorted(texts.source_rows(book).items()):
            found, _ = sds._source_atoms(source)
            for (path, offset), _fragments, text in found:
                varikas = varika_letters(text)
                if not varikas:
                    continue
                letters += len(varikas)
                sites = [(k, letter, "shewa", VARIKA_KIND) for k, letter in varikas]
                row = by_address.get((book, chapter, verse, path, offset))
                if row is None:
                    row = {
                        "book": book,
                        "chapter": chapter,
                        "verse": verse,
                        "path": list(path),
                        "offset": offset,
                        "form": sds.reduce_form(text),
                        "sites": sites,
                        "kind": VARIKA_KIND,
                    }
                    row["atom"], why = atom_number(texts, row)
                    if why:
                        unnumbered.append(
                            f"{_where(row)}, a letter with a varika: {why}"
                        )
                    own.append(row)
                    continue
                taken = {(k, mark) for k, _, mark, _ in row["sites"]}
                if taken & {(k, mark) for k, _, mark, _ in sites}:
                    raise ValueError(
                        f"{_where(row)}: the entry has a site at a shewa with a varika"
                    )
                row["sites"] = sorted(row["sites"] + sites)
                row["kind"] = entry_kind(row["sites"])
                joined.append(row)
    if unnumbered:
        raise ValueError(
            f"{len(unnumbered)} atoms cannot be numbered:\n" + "\n".join(unnumbered)
        )
    found_counts = {"entries": len(rows), "letters with a varika": letters}
    if found_counts != expected:
        raise ValueError(f"the census expected {expected} and found {found_counts}")
    everything = sorted(
        rows + own,
        key=lambda r: (
            bib_locales.ALL_BK39_IDS.index(r["book"]),
            r["chapter"],
            r["verse"],
            r["atom"],
        ),
    )
    words, key = [], []
    for n, row in enumerate(everything, 1):
        word, answers = _records(texts, f"E{n:05d}", row)
        if row["kind"] == VARIKA_KIND:
            answers["sidecar_form"] = None
            answers["rules_form"] = sds.apply_rules(row["form"])
        for site in answers["sites"]:
            site["sidecar_has"] = sidecar_has(site["kind"])
        words.append(word)
        key.append(answers)
    shared = Counter(
        (w["book"], w["chapter"], w["verse"], w["atom_in_verse"]) for w in words
    )
    census = {
        "checked": found_counts,
        "kinds_of_entries": dict(
            sorted(Counter(sidecar_kind(r) for r in rows).items())
        ),
        "letters with a varika": {
            "in atoms with an entry": sum(
                k == VARIKA_KIND for r in joined for *_, k in r["sites"]
            ),
            "entries they join": len(joined),
            "atoms without an entry, each a word": len(own),
            "letters in those atoms": sum(len(r["sites"]) for r in own),
        },
        "words": len(words),
        "words_by_kind": dict(sorted(Counter(r["kind"] for r in everything).items())),
        "sites_by_kind": dict(
            sorted(Counter(k for r in everything for *_, k in r["sites"]).items())
        ),
        "words_in_no_edition": [
            f"{w['id']} {w['book']} {w['chapter']}:{w['verse']}"
            for w in words
            if not w["read"]
        ],
        "atoms with two or more words": [
            f"{book} {chapter}:{verse} atom {atom}: {n} words"
            for (book, chapter, verse, atom), n in shared.items()
            if n > 1
        ],
    }
    return words, key, census


def sidecar_kind(row):
    """An entry's kind by its own sites, leaving out the varika sites ``population`` adds."""
    return entry_kind([s for s in row["sites"] if s[3] != VARIKA_KIND])
