"""Choose the full check's sites for an agent to confirm, and make the agent's sheets.

Ben's decisions of 2026-12-16 on the second pilot's decision page choose the sites: by 258-1
A, every site where the tools' definite answer differs from the sidecar's, and 600 other
sites chosen at random; by 263-3 B, also every site where the mark reader answers "other"
or "unreadable", while the locator's flags alone choose no site; by 263-4 B, Codex confirms
them. A word that the locator did not place in an edition is listed with its sites for the
agent to find on the page.

Ben's decision 267-1 A of the same day adds every site where the reader agrees with the
sidecar on a dagesh qal in the Simanim Tiqqun. Session 271 measured 6,448 dots on 35
pages of the two Simanim editions: in the Tiqqun, 28 of 388 dagesh ḥazaq squares measure
under the reader's ḥazaq limit, and the reader answers 7 of them qal, which agrees falsely
with a sidecar's qal; in the Tanakh, the reader's limits fit. Ben, answering session
267's recommendation of A: "I concur".

A dot that the reader answers "undistinguished", in the Simanim Tiqqun's qere font, whose
dagesh has one size, is set aside: neither compared with the sidecar nor chosen, as a dot
in Koren is never read. Ben's decision 4B of the same day: "4B, i.e. I concur with your
recommendation to use "undistinguished"".

``choose`` writes, under the sample's ``confirm/``:

- ``selection.json``: each chosen site with why it was chosen and the sidecar's answer,
  for Claude only, since the confirmation must be blind to both, and the words that MAM
  stores twice at one place, each chosen once (``_choices``);
- ``sample.json``: the chosen words, each with only its chosen editions and sites, ids
  unchanged, each site listing the editions it is chosen in;
- ``results.json`` and the review sheets, from ``pilot.run`` on that sample, which must
  give each chosen site the full run's answer again;
- ``not-placed.md``: one line for each word-edition the locator did not place.
"""

import json
import random

from scan_pages import editions
from sd_editions import mark_reader
from sd_editions import pilot

FLAGS = ("other", "unreadable")
DEFINITE = {"shewa": ("vocal", "resting"), "dot": ("hazaq", "qal")}
DIFFERS = "its definite answer differs from the sidecar's"
FLAGGED = "the reader answers {}"
TIQQUN_QAL = (
    "the reader agrees with the sidecar on a dagesh qal in the Simanim Tiqqun, where a"
    " small dagesh hazaq square can measure as a qal (decision 267-1, A)"
)
AT_RANDOM = "chosen at random from the other placed sites"
NOT_PLACED = "the locator did not place its word"


def _load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path, data):
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def _reason(site, answer, edition):
    """Why a placed site is chosen, or None for a site the tools and the sidecar agree on."""
    has = site["edition_has"]
    if has in FLAGS:
        return FLAGGED.format(has)
    if has not in DEFINITE[site["mark"]]:
        raise ValueError(f"unknown answer {has!r} at a {site['mark']}")
    if has != answer["sidecar_has"]:
        return DIFFERS
    if has == "qal" and edition == editions.SIMANIM_TIQQUN:
        return TIQQUN_QAL
    return None


def _same_word(first, row, key):
    """Fail unless a word stored twice has the same sites, answers and tools' answers."""

    def sites(r):
        return [
            (s["letter_number"], s["mark"], s["sidecar_has"])
            for s in key[r["id"]]["sites"]
        ]

    def tools(r):
        return [
            (s["letter_number"], s["mark"], s["edition_has"])
            for s in r.get("sites", ())
        ]

    if (
        sites(first) != sites(row)
        or first["located"] != row["located"]
        or tools(first) != tools(row)
    ):
        raise ValueError(
            f"{first['id']} and {row['id']} are one atom of {row['edition']} but differ"
        )


def _choices(results, words, key):
    """Return (chosen sites, the other placed sites, the sites set aside, the word-editions
    not placed, copies).

    A verse whose template holds an atom in two stored parameters, or a Decalogue verse
    with its two cantillations, has two words at one place of an edition's page, which
    the tools measure twice. Each such place is chosen once, by its first word; ``copies``
    maps that word's id to the other's, which must have the same sites and answers. A
    site answered UNDISTINGUISHED is set aside.
    """
    chosen, others, set_aside, not_placed = [], [], [], []
    first, copies = {}, {}
    for row in results:
        word = words[row["id"]]
        place = (
            row["edition"],
            word["book"],
            word["chapter"],
            word["verse"],
            word["atom_in_verse"],
        )
        if place in first:
            _same_word(first[place], row, key)
            twins = copies.setdefault(first[place]["id"], [])
            if row["id"] not in twins:
                twins.append(row["id"])
            continue
        first[place] = row
        answers = {(s["letter_number"], s["mark"]): s for s in key[row["id"]]["sites"]}

        def choice(site, reason, read):
            answer = answers[site["letter_number"], site["mark"]]
            return {
                "id": row["id"],
                "edition": row["edition"],
                "page": row["page"],
                "letter_number": site["letter_number"],
                "mark": site["mark"],
                "kind": answer["kind"],
                "sidecar_has": answer["sidecar_has"],
                "edition_has": read["edition_has"] if read else None,
                "measure": read["measure"] if read else None,
                "reason": reason,
            }

        if not row["located"]:
            not_placed.append(row)
            for site in pilot.sites_to_read(word, row["edition"]):
                chosen.append(choice(site, NOT_PLACED, None))
            continue
        for site in row["sites"]:
            if site["edition_has"] == mark_reader.UNDISTINGUISHED:
                set_aside.append(choice(site, None, site))
                continue
            answer = answers[site["letter_number"], site["mark"]]
            reason = _reason(site, answer, row["edition"])
            (chosen if reason else others).append(choice(site, reason, site))
    return chosen, others, set_aside, not_placed, copies


def _confirm_sample(words, chosen):
    """The chosen words, each with only its chosen editions and sites."""
    editions = {}
    for c in chosen:
        site_eds = editions.setdefault(c["id"], {})
        site_eds.setdefault((c["letter_number"], c["mark"]), set()).add(c["edition"])
    out = []
    for wid, word in words.items():
        if wid not in editions:
            continue
        site_eds = editions[wid]
        read = [ed for ed in word["read"] if any(ed in e for e in site_eds.values())]
        out.append(
            word
            | {
                "sites": [
                    site
                    | {
                        "editions": [
                            ed
                            for ed in read
                            if ed
                            in site_eds.get((site["letter_number"], site["mark"]), ())
                        ]
                    }
                    for site in word["sites"]
                    if (site["letter_number"], site["mark"]) in site_eds
                ],
                "read": read,
                "pages": {ed: word["pages"][ed] for ed in read},
            }
        )
    return out


def _not_placed_line(word, row):
    page = pilot._page_of(word, row["edition"])
    turn = page.get("rotation_clockwise", 0)
    turned = f", turned {turn} degrees clockwise to read" if turn else ""
    sites = "; ".join(
        f"letter {s['letter_number']} ({s['letter']}) {s['mark']}"
        for s in pilot.sites_to_read(word, row["edition"])
    )
    return (
        f"- {row['id']}, {row['edition']}, {row['page']}{turned},"
        f" {word['book']} {word['chapter']}:{word['verse']}, {word['word']}: {sites}"
    )


def _check_again(chosen, confirm_results):
    """Fail unless the run on the selection gives every chosen site the full run's answer."""
    again = {}
    for row in confirm_results:
        if not row["located"]:
            again[row["id"], row["edition"]] = None
            continue
        for site in row["sites"]:
            key = row["id"], row["edition"], site["letter_number"], site["mark"]
            again[key] = site["edition_has"]
    wrong = []
    for c in chosen:
        if c["reason"] == NOT_PLACED:
            if again.get((c["id"], c["edition"]), "missing") is not None:
                wrong.append(f"{c['id']} {c['edition']}: placed on the second run")
            continue
        key = c["id"], c["edition"], c["letter_number"], c["mark"]
        if again.get(key) != c["edition_has"]:
            wrong.append(f"{key}: {c['edition_has']} then {again.get(key)}")
    tiles = sum(len(row.get("sites", ())) for row in confirm_results)
    placed = sum(c["reason"] != NOT_PLACED for c in chosen)
    if tiles != placed:
        wrong.append(f"{placed} placed sites chosen, {tiles} tiles made")
    if wrong:
        raise ValueError("the run on the selection differs:\n" + "\n".join(wrong))


def choose(out_dir, n_random, seed):
    """Choose the sites to confirm in ``out_dir`` and run the tools on them; return a summary."""
    full = _load(out_dir / "results.json")
    words = {w["id"]: w for w in _load(out_dir / "sample.json")["words"]}
    key = {w["id"]: w for w in _load(out_dir / "key.json")["words"]}
    chosen, others, set_aside, not_placed, copies = _choices(
        full["results"], words, key
    )
    rng = random.Random(seed)
    for c in rng.sample(others, n_random):
        chosen.append(c | {"reason": AT_RANDOM})
    confirm = out_dir / "confirm"
    if (confirm / "selection.json").exists():
        raise FileExistsError(f"{confirm / 'selection.json'} exists")
    confirm.mkdir(exist_ok=True)
    reasons = {}
    for c in chosen:
        reasons[c["reason"]] = reasons.get(c["reason"], 0) + 1
    summary = {
        "sites chosen": len(chosen),
        "by reason": dict(sorted(reasons.items())),
        "placed sites not chosen": len(others) - n_random,
        "sites answered undistinguished, set aside": len(set_aside),
        "word-editions not placed": len(not_placed),
        "words stored twice, chosen once": len(copies),
        "random": {"sites": n_random, "seed": seed},
    }
    _write_json(
        confirm / "selection.json",
        {
            "description": (
                "The sites chosen for the confirming agent, with why each was chosen and"
                " the sidecar's answer: for Claude only, since the confirmation is blind"
                f" to both. Chosen by py/main_sd_editions.py select with {n_random} sites"
                f" at random, seed {seed}."
            ),
            "summary": summary,
            "sites": chosen,
            "copies": copies,
        },
    )
    _write_json(
        confirm / "sample.json",
        {
            "description": (
                "The words chosen for confirmation, each with only its chosen editions"
                " and sites; a site's editions are those it is chosen in. Ids are the"
                " full check's. word is MAM's pointing with both distinctions folded to"
                " ordinary shewa and dagesh; letter_number counts the word's letters"
                " from 1, right to left; pages come from MAM-basics' scan-pages index."
            ),
            "words": _confirm_sample(words, chosen),
        },
    )
    # keep_going, since a page that raised an error in the full run, whose words are
    # listed as not placed, raises it again here.
    doc = pilot.run(confirm, make_tiles=True, page_words="none", keep_going=True)
    _check_again(chosen, doc["results"])
    lines = [
        "# Words not placed",
        "",
        "Each line is a word that the locator did not place on its page in one edition:",
        "its id, the edition, the page, the verse, MAM's word with both distinctions",
        "folded to an ordinary shewa and dagesh, and each site to answer, its letter",
        "counted from 1, right to left.",
        "",
    ]
    lines += [_not_placed_line(words[row["id"]], row) for row in not_placed]
    (confirm / "not-placed.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8", newline="\n"
    )
    summary["tiles"] = sum(len(row.get("sites", ())) for row in doc["results"])
    return summary
