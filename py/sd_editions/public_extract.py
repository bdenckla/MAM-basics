"""Export the full check's comparison, with its later changes, as a public extract and crops.

The full check compared the Sheva-dagesh sidecar with Koren, the Simanim Tanakh and the
Simanim Tiqqun at 1,602 chosen sites, and Codex confirmed each site, blind, on its scan. Its
record is in MAM-private, ``shadow/Sheva-dagesh-sidecar/full-check-2026-12-16/``:
``analysis.json`` holds the comparison as first recorded, and eleven later records change it,
each kept apart from ``analysis.json``:

* ``turned-17/outcomes.json``: 17 pages had been scanned upside down. Turned, they were read
  again, and Codex confirmed 9 sites there (decision 277-2 A). At the other 130 sites on
  those pages the tools now agree with the sidecar, but no agent had confirmed them, so
  this record leaves them undetermined.
* ``reread-simanim-dots-2026-12-16/comparison.json``: decision 281-1 A records 3 Simanim
  Tanakh dagesh sites as agreeing with the sidecar, since the scan has the edition's
  dagesh ḥazaq square at the site's letter.
* ``type-scale-280-1/``: decision 280-1 A. Codex confirmed again 4 Simanim Tanakh shewa
  sites in smaller type, with no outcome changed (``outcomes.json``), and 2 Simanim Tiqqun
  dots in its qere font, which has one size of dagesh, are undetermined
  (``qere-font-outcomes.json``).
* ``recheck-289/``: Codex's blind recheck of session 289's plan, after Ben's message to
  session 289 on 2026-12-17 (``comparison_page`` gives his words), in ``outcomes.json``.
  Part A: the 130 sites on the turned pages that ``turned-17/outcomes.json`` leaves
  undetermined, which Codex has now confirmed on the turned scans. Part B: the 57 Koren
  sites that ``analysis.json`` records as the ketiv's letters, since the full check looked
  only at Koren's text there. Koren has each such qere, pointed, in its margin beside the
  line, and Codex found the site's mark in it. Then decision 292-2 A
  (``decision-292-2.json``) records 1 Part A Simanim Tanakh dagesh site as agreeing with
  the sidecar, as 281-1 A did, since the scan has the edition's dagesh ḥazaq square at
  the site's letter. No site keeps the outcome for the ketiv's letters, so by Ben's
  "292-3: A" the extract has no such outcome.
* ``koren-qere-293/outcomes.json``: Codex's blind check of Koren's marginal qere at 3 of the
  71 sites where it could not find the letter in the full check, after Ben's message to
  Claude's commander on 2026-12-17 (``comparison_page`` gives his words). At each, Koren's
  text has the accented ketiv, where the locator placed the atom, and the full check showed
  Codex only the text; Koren has the qere, pointed, in its outer margin beside the line, and
  Codex found the site's mark there. At Joshua 18:19 Koren's qere has a vav after the tav, a
  ḥolam male where MAM's atom has a ḥolam ḥaser on the tav, so the site's letter, the tsadi,
  is MAM's second and Koren's third; the row says so through its adjustment. That leaves 68
  sites where Codex could not find the letter.
* ``koren-six-301/outcomes.json``: Ben's verdict at 1 Chronicles 7:18, one of the other 3
  Koren sites among the 71, as his decision 301-2 A of 2026-12-18 has the extract carry it
  (``comparison_page`` gives his words). Koren divides MAM's atom into two atoms with a
  space, so the site is incomparable with MAM's atom: a new outcome, with that division as
  its reason. The extract does not say what Koren has there, since Codex did not find the
  letter. That leaves 67 sites where Codex could not find the letter.
* ``koren-atoms-301/outcomes.json``: Codex's blind check of Koren at the last 2 of those 6
  Koren sites, Psalms 74:5 and Ezra 10:9, by Ben's decision 301-1 A of the same message.
  At each, the locator's box was off the atom, and Ben's review of the 71 sites found where
  the atom is; Codex was shown a tile of the atom there, with a bar over the site's letter,
  and found the site's mark. Each row's placement says that a review found the atom, and
  its line is the locator's only where the tile's box is on the locator's line: at Psalms
  74:5 the review found the atom a line lower, so that row has no line. That leaves 65 sites
  where Codex could not find the letter, none of them in Koren.
* ``qamats-304/outcomes.json``: Ben's decision 304-4 C of 2026-12-18 at Jeremiah 37:1, with
  his flag (``comparison_page`` gives his words). At the 2 sites on the nun of MAM's atom,
  Koren's and the Simanim Tanakh's, the sidecar's entry makes the shewa vocal and each
  edition has it resting, and the outcome stays "differs". The record gives the reason, a
  qamats: each edition has a qamats qatan under the kaf, where MAM's data has a plain
  qamats, as session 304 saw on the scans, and the nun has no dagesh ḥazaq, so in each
  edition the nun, with its resting shewa, closes the qamats qatan's syllable. Each row gains
  ``differs_because``, null at every other site, and the adjustment decision-304-4. Both rows
  keep their crops.
* ``bgdkft-306/outcomes.json``: Ben's decisions 306-1 A and 306-2 A of 2026-12-18, after
  his message to Claude's commander that day (``comparison_page`` gives his words). A
  dagesh qal stands only in bet, gimel, dalet, kaf, pe and tav, and a dot in a vav is a
  shuruq dot or a dagesh ḥazaq, so by 306-1 A no site at a dot in a vav is compared: the
  extract drops its 81 such rows, 42 in the Simanim Tanakh and 39 in the Simanim Tiqqun,
  and their 7 crops. That leaves 1,521 rows, and 58 sites where Codex could not find the
  letter. By 306-2 A the 2 Simanim Tiqqun sites in its qere font, which has one size of
  dagesh, are incomparable, with that reason and no mark of the edition's. By 306-4 A a
  dagesh site on any other letter than the six raises (``_sidecar_mark``).
* ``simanim-atoms-296g/outcomes.json``: Codex's blind check of those 58 sites, 27 in the
  Simanim Tanakh and 31 in the Simanim Tiqqun, by Ben's decision 296-6 A of 2026-12-18
  (``comparison_page`` gives his words). At each, the locator's box was off the atom; in
  Ben's review of the sites where Codex could not find the letter, Claude found the atom on
  the scan, by OCR checked by eye or by eye, and Codex was shown a tile of the atom there,
  with a bar over the site's letter, and found the site's mark. Each row's placement and line
  follow the seventh record's rule. That leaves no site where Codex could not find the
  letter.
* ``sidecar-changes-311/outcomes.json``: Ben's decision 311-1 A of 2026-12-20
  (``comparison_page`` gives his words). Each change to the sidecar since the check at an
  atom that the comparison keeps, with the decision that made it: by 282-2 B of 2026-12-17
  and 304-5 A of 2026-12-18 the entries at Jeremiah 49:28 and Isaiah 53:12 left the sidecar,
  whose rules give each site's shewa resting, as the editions have it, so the 3 sites there
  agree in the same notation. ``export`` then checks every row against the live sidecar
  (``_live_sidecar_words``) and raises at a row whose atom has changed with no line in the
  record, so that the extract's sidecar side is the live sidecar's.

``export`` applies the eleven, checking each change against the state it changes, and
writes one row for each site that stays into ``sheva-dagesh-editions/sites.json``, a study
folder at this repository's top level. It also cuts a crop of the scan for each site whose outcome is
not agreement in the same notation, whose word the locator placed and whose letter Codex
found, into ``sheva-dagesh-editions/img/``, and removes any other crop there. Then
``comparison_page`` renders the page, ``sheva-dagesh-editions/index.html``, from the extract
and the crops, reading nothing else, and the static pages of chosen sites in the published
site's ``gh-pages/sheva-dagesh-subsets/``, by Ben's answer to decision 315-1 of 2026-12-20.

Ben chose this public extract and page on 2026-12-17, answering session 287's decision
287-3, "287-3: A", and, before anything was committed, put them in a study folder of their
own rather than in the published site, "289-5: A" (``comparison_page`` gives his words).
The extract holds only categorical marks, no transcription of the editions' text: MAM's
atom, the site's letter, and the sidecar's and the edition's marks. Each row also has
MAM's atom with the sidecar's distinctions, ``sidecar_word``, from the check's
``key.json`` or, where the sidecar has changed at the atom since, from the eleventh record,
for the letters that the page shows under each atom, with those distinctions
(``comparison_page`` gives Ben's words of 2026-12-18 that asked for them).

Every crop is a word's box from the locator with a margin, at the scan's own resolution,
from the run whose tile Codex looked at: ``confirm/results.json``, or, on the 17 turned
pages, ``turned-17/results.json``. Where Codex found the locator's placement right, a red
bar above the crop marks the site's letter; where Codex found it wrong or was unsure, the
crop is wider, to take in the word's neighbours, and has no bar. A word the locator did not
place has no crop, and neither has a site where Codex could not find the letter: Codex found
the locator's placement wrong at each of those, and its box, even widened, can show other
words only, as the Simanim Tiqqun's crops at E00106 and E00916 did. A site found in
Koren's marginal qere, by Part B of ``recheck-289/outcomes.json`` or by
``koren-qere-293/outcomes.json``, has instead a crop of the margin where Codex found the
qere: the band and the strip of Codex's tile on that side, with no bar, since the locator
placed the ketiv in the text and not the qere in the margin. The site that
``koren-six-301/outcomes.json`` makes incomparable has no crop either: Codex could not find
its letter, and a crop would show what Koren has there, which decision 301-2 A leaves
unsaid. The 2 sites that ``bgdkft-306/outcomes.json`` makes incomparable keep their crops,
since Codex found each letter: the crop shows the atom in the qere font that makes the site
incomparable. The 2 sites of ``koren-atoms-301/outcomes.json`` agree with the sidecar in the same
notation, and the 58 of ``simanim-atoms-296g/outcomes.json`` agree with it, 55 shewa sites in the
same notation and 3 dagesh sites, so none of them has a crop; a site found by review whose
outcome wanted one would raise, since the locator's box is off its atom. The 3 sites of
``sidecar-changes-311/outcomes.json`` agree in the same notation once the sidecar's change is
applied, so their crops leave ``img/``.
"""

from collections import Counter
from collections import defaultdict
import json

from PIL import Image
from PIL import ImageDraw

from mb_cmn import bib_locales
from mb_cmn import paths
from mb_cmn import provenance
from mb_cmn import uni_denorm
from phonetic_mam import sds
from sd_editions import comparison_page as page
from sd_editions import pilot
from sd_editions import sample
from sd_editions import word_locator

FULL_CHECK = "full-check-2026-12-16"
EDITIONS = ("koren", "simanim-tanakh", "simanim-tiqqun")
SITES_BY_EDITION = {"koren": 742, "simanim-tanakh": 579, "simanim-tiqqun": 281}
# The sites that stay, after bgdkft-306/outcomes.json takes out every site at a dot in a vav.
SITES_KEPT_BY_EDITION = {"koren": 742, "simanim-tanakh": 537, "simanim-tiqqun": 242}

AGREES_SAME = "agrees, same notation"
AGREES_DIFFERENT = "agrees, different notation"
AGREES = "agrees"
DIFFERS = "differs"
UNDETERMINED = "undetermined"
INCOMPARABLE = "incomparable"
OUTCOMES = (AGREES_SAME, AGREES_DIFFERENT, AGREES, DIFFERS, UNDETERMINED, INCOMPARABLE)
# analysis.json's outcome at the 57 Koren sites in a qere, each of which the recheck
# changes; decision 292-3 A keeps it out of the extract.
KETIV = "no mark at the letter: the edition has the ketiv's letters there"
# The outcomes whose sites get no crop: agreement in the same notation.
NO_CROP = (AGREES_SAME, AGREES)

CANNOT_FIND = "Codex cannot find the letter"
UPSIDE_DOWN = "the scan is upside down"
WAS_UPSIDE_DOWN = "the scan was upside down"
QERE_FONT = "in the qere font, which has one size of dagesh"
DIVIDED_ATOM = "Koren divides MAM's atom into two atoms with a space"
IN_QERE_FONT = (
    "the Simanim Tiqqun has the atom in its qere font, which has one size of dagesh"
)
# Each reason that koren-six-301/outcomes.json or bgdkft-306/outcomes.json gives for
# incomparable, and the extract's wording of it, which follows the house prose that
# py/tests/test_prose_conventions.py checks.
INCOMPARABLE_BECAUSE = {
    "Koren's word division differs from MAM's": DIVIDED_ATOM,  # prose-ok: the record's value
    IN_QERE_FONT: IN_QERE_FONT,
}
QAMATS_QATAN_BEFORE = (
    "the edition has a qamats qatan on the letter before, where MAM's data has a plain"
    " qamats, and the shewa's letter has no dagesh ḥazaq, so the edition's shewa is resting,"
    " to close the qamats qatan's syllable"
)
# Each reason that qamats-304/outcomes.json gives for a difference that flows from another,
# and the extract's wording of it.
DIFFERS_BECAUSE = {"qamats": QAMATS_QATAN_BEFORE}

# What a later record did to a site; the page's generator says each in prose.
TURNED_CONFIRMED = "turned-confirmed"
TURNED_UNCONFIRMED = "turned-unconfirmed"
DECISION_281_1 = "decision-281-1"
SMALLER_TYPE = "smaller-type"
QERE_FONT_DOT = "qere-font"
TURNED_RECHECKED = "turned-rechecked"
MARGINAL_QERE = "marginal-qere"
DECISION_292_2 = "decision-292-2"
MARGINAL_QERE_FOUND = "marginal-qere-found"
MARGINAL_QERE_FOUND_HOLAM_MALE = "marginal-qere-found-holam-male"
DECISION_301_2 = "decision-301-2"
REVIEW_FOUND = "review-found"
DECISION_304_4 = "decision-304-4"
DECISION_306_2 = "decision-306-2"
DECISION_296_6 = "decision-296-6"
# Each decision by which the sidecar has changed at an atom since the check, as
# sidecar-changes-311/outcomes.json names it, and the adjustment it gives the atom's rows.
DECISION_282_2 = "decision-282-2"
DECISION_304_5 = "decision-304-5"
SIDECAR_CHANGED_BY = {"282-2 B": DECISION_282_2, "304-5 A": DECISION_304_5}
# The adjustments of a site whose atom a review found off the locator's box.
REVIEW_FOUND_BY = (REVIEW_FOUND, DECISION_296_6)
# The adjustments of an incomparable site.
INCOMPARABLE_BY = (DECISION_301_2, DECISION_306_2)

# Codex's verdict on the locator's placement of the word, and the three cases with none.
RIGHT, WRONG, UNSURE = "right", "wrong", "unsure"
NOT_PLACED = "not placed"
UNCONFIRMED = "unconfirmed"
IN_MARGIN = "marginal qere"
BY_REVIEW = "found by review"
RECHECK = "recheck-289/outcomes.json"
RECHECK_PART_A, RECHECK_PART_B = 130, 57
RECHECK_292_2 = "recheck-289/decision-292-2.json"
KOREN_QERE = "koren-qere-293/outcomes.json"
KOREN_QERE_SITES = 3
KOREN_SIX = "koren-six-301/outcomes.json"
KOREN_SIX_SITES = 1
KOREN_ATOMS = "koren-atoms-301/outcomes.json"
KOREN_ATOMS_SITES = 2
QAMATS_304 = "qamats-304/outcomes.json"
# Decision 304-4 C: the two sites, Koren's and the Simanim Tanakh's, on the nun of one atom
# at Jeremiah 37:1.
QAMATS_304_ID = "E04939"
QAMATS_304_EDITIONS = ("koren", "simanim-tanakh")
BGDKFT_306 = "bgdkft-306/outcomes.json"
# Decision 306-1 A: the population's sites at a dot in a vav, the extract's rows among them
# by edition, and those rows where Codex could not find the letter.
BGDKFT_306_POPULATION = 857
BGDKFT_306_LEAVING = {"simanim-tanakh": 42, "simanim-tiqqun": 39}
BGDKFT_306_CANNOT_FIND = (
    "E00549",
    "E00911",
    "E00913",
    "E00916",
    "E05680",
    "E07145",
    "E07991",
)
# Decision 306-2 A: the 2 Simanim Tiqqun sites in its qere font.
BGDKFT_306_SITES = 2
SIMANIM_ATOMS = "simanim-atoms-296g/outcomes.json"
# Decision 296-6 A: the 58 sites where Codex could not find the letter after the ninth
# later record, by edition.
SIMANIM_ATOMS_SITES = {"simanim-tanakh": 27, "simanim-tiqqun": 31}
# The books that simanim-atoms-296g/outcomes.json names in its verses, by their English
# names there.
SIMANIM_ATOMS_BOOKS = {
    "Genesis": bib_locales.BK_GENESIS,
    "Exodus": bib_locales.BK_EXODUS,
    "Leviticus": bib_locales.BK_LEVIT,
    "Numbers": bib_locales.BK_NUMBERS,
    "Deuteronomy": bib_locales.BK_DEUTER,
    "Joshua": bib_locales.BK_JOSHUA,
    "2 Kings": bib_locales.BK_SND_KGS,
    "Jeremiah": bib_locales.BK_JEREM,
    "Ezekiel": bib_locales.BK_EZEKIEL,
    "Zechariah": bib_locales.BK_ZEKHAR,
    "Psalms": bib_locales.BK_PSALMS,
    "Esther": bib_locales.BK_ESTHER,
}
SIDECAR_CHANGES = "sidecar-changes-311/outcomes.json"
# The one kind of change to the sidecar that this exporter applies: the atom's entry left
# the sidecar, so that SDS's rules give its distinctions.
ENTRY_DELETED = "entry deleted"
# The sites where Codex could not find the letter, after the fifth later record, the
# sixth, the seventh, the ninth and the tenth.
CANNOT_FIND_AFTER_KOREN_QERE = 68
CANNOT_FIND_AFTER_KOREN_SIX = 67
CANNOT_FIND_AFTER = 65
CANNOT_FIND_AFTER_BGDKFT = 58
CANNOT_FIND_AFTER_SIMANIM_ATOMS = 0
# The least share of the shorter box's height by which a review's box and the locator's
# must overlap for the review's atom to be on the locator's line.
SAME_LINE_OVERLAP = 0.5
# The marginal qere's letters against MAM's atom, as koren-qere-293/outcomes.json records
# them, and the adjustment each gives its row.
KOREN_QERE_LETTERS = {
    "MAM's atom's letters": MARGINAL_QERE_FOUND,
    (
        "MAM's atom's letters and a vav after the first: a ḥolam male where MAM's atom has"
        " a ḥolam ḥaser on the first letter"
    ): MARGINAL_QERE_FOUND_HOLAM_MALE,
}

MARGIN_EM = 0.6  # a crop's margin, in ems, as the review sheets' tiles have
WIDE_MARGIN_EM = 2.0  # where Codex found the placement wrong or was unsure
BAR_H = 10
RED = (220, 0, 0)
JPEG_QUALITY = 90


def _load(folder, rel):
    return json.loads((folder / rel).read_text(encoding="utf-8"))


def _site_key(row):
    """A row's key in the check's records, which name the mark shewa or dot."""
    return row["id"], row["edition"], row["letter_number"], row["_full_check_mark"]


def _page_record(word, edition, scan):
    [record] = [p for p in word["pages"][edition] if p["page"] == scan]
    return record


def _sidecar_word(word, key, site):
    """MAM's atom with the distinctions that the check compared, from key.json.

    That is the sidecar's entry for the atom, or, at an atom with a varika and no entry,
    SDS's rules, in the sidecar's own notation: HEBREW POINT SHEVA NA MUDGASH for a vocal
    shewa and HEBREW POINT DAGESH HAZAQ MUDGASH for a dagesh ḥazaq.  Folded, it must be
    the atom that word gives.  ``export`` checks that it has the sidecar's mark at the
    site's letter (``_sidecar_mark``) once the ninth later record has taken out every site
    at a dot in a vav.
    """
    marked = (
        key["sidecar_form"] if key["sidecar_form"] is not None else key["rules_form"]
    )
    if sds.fold(marked) != word["word"]:
        raise ValueError(f"{site['id']}: key.json's atom is not sample.json's")
    if not uni_denorm.has_std_mark_order(marked):
        raise ValueError(f"{site['id']}: key.json's atom is not in MAM-normal order")
    return marked


def _sidecar_mark(row):
    """The sidecar's mark at the row's letter, from its sidecar_word.

    A dagesh site's letter is bet, gimel, dalet, kaf, pe or tav, the only letters where a
    dagesh qal stands; a dagesh site on any other letter raises (Ben's decision 306-4 A).
    """
    cluster = _letters(row["sidecar_word"])[row["letter_number"] - 1]
    if row["mark"] == "shewa":
        return "vocal" if sds.SHEVA_NA in cluster else "resting"
    if row["mark"] != "dagesh":
        raise ValueError(f"{row['id']}: unknown mark {row['mark']!r}")
    if cluster[0] not in sds.BGDKPT:
        raise ValueError(
            f"{row['id']}: a dagesh site on {row['letter']}, outside bet, gimel, dalet,"
            " kaf, pe and tav"
        )
    return "hazaq" if sds.DAGESH_XAZAQ in cluster else "qal"


def _base_rows(folder):
    """One row per site of analysis.json, as first recorded."""
    analysis = _load(folder, "analysis.json")
    words = {w["id"]: w for w in _load(folder, "sample.json")["words"]}
    keys = {w["id"]: w for w in _load(folder, "key.json")["words"]}
    rows = []
    for site in analysis["sites"]:
        word = words[site["id"]]
        if not uni_denorm.has_std_mark_order(word["word"]):
            raise ValueError(f"{site['id']}: MAM's atom is not in MAM-normal order")
        [sample_site] = [
            s for s in word["sites"] if s["letter_number"] == site["letter_number"]
        ]
        record = _page_record(word, site["edition"], site["page"])
        codex = site["codex"]
        if site["tile"] is None:
            if not codex["found"]:
                raise ValueError(f"{site['id']}: Codex did not find the word")
            placement = NOT_PLACED
        else:
            placement = codex["placed"]
        if placement not in (RIGHT, WRONG, UNSURE, NOT_PLACED):
            raise ValueError(f"{site['id']}: unknown placement {placement!r}")
        rows.append(
            {
                "id": site["id"],
                "book": word["book"],
                "chapter": word["chapter"],
                "verse": word["verse"],
                "atom": word["atom_in_verse"],
                "word": word["word"],
                "sidecar_word": _sidecar_word(word, keys[site["id"]], site),
                "letter_number": site["letter_number"],
                "letter": sample_site["letter"],
                "mark": {"shewa": "shewa", "dot": "dagesh"}[site["mark"]],
                "varika": site["varika"],
                "edition": site["edition"],
                "scan": site["page"],
                "printed_page": record.get("printed_page"),
                "placement": placement,
                "sidecar_has": site["sidecar_has"],
                "edition_has": site["edition_has"],
                "outcome": site["outcome"],
                "undetermined_because": site["undetermined_because"],
                "incomparable_because": None,
                "differs_because": None,
                "adjustment": None,
                "_full_check_mark": site["mark"],
                "_upside_down": site["upside_down_page"],
                "_margin": None,
                "_review": None,
            }
        )
    return rows


def _by_key(rows):
    out = {}
    for row in rows:
        key = _site_key(row)
        if key in out:
            raise ValueError(f"two rows for {key}")
        out[key] = row
    return out


def _expect(row, field, value, record):
    if row[field] != value:
        raise ValueError(
            f"{record}: {row['id']} {row['edition']} has {field} {row[field]!r},"
            f" not {value!r}"
        )


def _apply_turned(rows_by_key, folder):
    """turned-17/outcomes.json: 9 sites confirmed now, 130 still undetermined."""
    record = "turned-17/outcomes.json"
    doc = _load(folder, record)
    confirmed = set()
    for site in doc["sites"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "outcome", site["full_check"]["outcome"], record)
        _expect(row, "undetermined_because", UPSIDE_DOWN, record)
        codex = site["codex"]
        row.update(
            edition_has=site["edition_has"],
            outcome=site["outcome"],
            undetermined_because=None,
            adjustment=TURNED_CONFIRMED,
            placement=codex["placed"] if site["tile"] else NOT_PLACED,
        )
        confirmed.add(key)
    for site in doc["full_check_sites"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        if key in confirmed:
            if site["now"] != "confirmed by Codex now":
                raise ValueError(
                    f"{record}: {key} is confirmed but says {site['now']!r}"
                )
            continue
        _expect(row, "outcome", site["full_check_outcome"], record)
        if site["now"] != "the tools now agree with the sidecar; not confirmed":
            raise ValueError(f"{record}: {key}: unknown state {site['now']!r}")
        if site["tools_now"] != row["sidecar_has"]:
            raise ValueError(
                f"{record}: {key}: the tools do not agree with the sidecar"
            )
        row.update(
            undetermined_because=WAS_UPSIDE_DOWN,
            adjustment=TURNED_UNCONFIRMED,
            placement=UNCONFIRMED,
        )
    upside = [r for r in rows_by_key.values() if r["_upside_down"]]
    if len(confirmed) != 9 or len(upside) != 139:
        raise ValueError(f"{record}: {len(confirmed)} confirmed, {len(upside)} sites")
    if any(r["adjustment"] is None for r in upside):
        raise ValueError(f"{record}: a site on a turned page is not in it")


def _apply_281_1(rows_by_key, folder):
    """Decision 281-1 A: 3 Simanim Tanakh dagesh sites agree with the sidecar."""
    record = "reread-simanim-dots-2026-12-16/comparison.json"
    doc = _load(folder, record)
    decided = doc["decision 281-1"]["sites recorded as agreeing with the sidecar"]
    sites = {
        s["id"]: s for s in doc["Codex's marks the crops contest (decision 281-1)"]
    }
    if sorted(decided) != sorted(sites):
        raise ValueError(f"{record}: decided sites are not the contested ones")
    for wid in decided:
        site = sites[wid]
        letter_number = int(site["letter"].split()[0])
        key = wid, site["edition"], letter_number, "dot"
        row = rows_by_key[key]
        _expect(row, "outcome", DIFFERS, record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        row.update(
            edition_has=site["sidecar_has"], outcome=AGREES, adjustment=DECISION_281_1
        )


def _apply_280_1(rows_by_key, folder):
    """Decision 280-1 A: 4 shewa marks in smaller type unchanged, 2 qere-font dots
    undetermined."""
    record = "type-scale-280-1/outcomes.json"
    for site in _load(folder, record)["sites"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "outcome", site["full_check_outcome"], record)
        if site["changed"] or site["outcome"] != row["outcome"]:
            raise ValueError(f"{record}: {key} changed; this exporter expects none to")
        _expect(row, "edition_has", site["edition_has"], record)
        row["adjustment"] = SMALLER_TYPE
    record = "type-scale-280-1/qere-font-outcomes.json"
    for site in _load(folder, record)["sites"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "outcome", site["full_check"]["outcome"], record)
        if site["undetermined_because"] != QERE_FONT:
            raise ValueError(f"{record}: {key}: unknown reason")
        row.update(
            edition_has=None,
            outcome=UNDETERMINED,
            undetermined_because=QERE_FONT,
            adjustment=QERE_FONT_DOT,
        )


def _recheck_mark(site, key, record=RECHECK):
    """A recheck site's edition_has, outcome and reason, checked against its marks."""
    outcome = site["outcome"]
    if outcome == INCOMPARABLE:
        # Only Ben's verdict, through koren-six-301/outcomes.json, makes a site so.
        raise ValueError(f"{record}: {key}: incomparable in a check by Codex")
    if outcome not in (AGREES_SAME, AGREES_DIFFERENT, AGREES, DIFFERS, UNDETERMINED):
        raise ValueError(f"{record}: {key}: unknown outcome {outcome!r}")
    if outcome == UNDETERMINED:
        if (
            site["undetermined_because"] != CANNOT_FIND
            or site["edition_has"] is not None
        ):
            raise ValueError(f"{record}: {key}: an unknown reason, or a mark")
    elif site["undetermined_because"] is not None:
        raise ValueError(f"{record}: {key}: a reason with no undetermined outcome")
    return site["edition_has"], outcome, site["undetermined_because"]


def _apply_recheck_289(rows_by_key, folder):
    """recheck-289/outcomes.json: Part A, the 130 turned-page sites left unconfirmed;
    Part B, the 57 Koren ketiv sites, found in Koren's marginal qere."""
    doc = _load(folder, RECHECK)
    if len(doc["part_a"]) != RECHECK_PART_A or len(doc["part_b"]) != RECHECK_PART_B:
        raise ValueError(f"{RECHECK}: not {RECHECK_PART_A} and {RECHECK_PART_B} sites")
    for site in doc["part_a"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "adjustment", TURNED_UNCONFIRMED, RECHECK)
        _expect(row, "placement", UNCONFIRMED, RECHECK)
        _expect(row, "outcome", UNDETERMINED, RECHECK)
        _expect(row, "undetermined_because", WAS_UPSIDE_DOWN, RECHECK)
        _expect(row, "sidecar_has", site["sidecar_has"], RECHECK)
        placed = site["codex"]["placed"]
        if placed not in (RIGHT, WRONG, UNSURE):
            raise ValueError(f"{RECHECK}: {key}: unknown placement {placed!r}")
        has, outcome, because = _recheck_mark(site, key)
        if because == CANNOT_FIND and placed != WRONG:
            raise ValueError(
                f"{RECHECK}: {key}: Codex cannot find a well-placed letter"
            )
        row.update(
            edition_has=has,
            outcome=outcome,
            undetermined_because=because,
            adjustment=TURNED_RECHECKED,
            placement=placed,
        )
    if any(r["adjustment"] == TURNED_UNCONFIRMED for r in rows_by_key.values()):
        raise ValueError(f"{RECHECK}: a turned site is still unconfirmed")
    for site in doc["part_b"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "koren", RECHECK)
        _expect(row, "_full_check_mark", "shewa", RECHECK)
        _expect(row, "outcome", KETIV, RECHECK)
        _expect(row, "adjustment", None, RECHECK)
        _expect(row, "sidecar_has", site["sidecar_has"], RECHECK)
        # This exporter handles the one place Codex found every marginal qere.
        if site["codex"]["found"] != "beside the line":
            raise ValueError(f"{RECHECK}: {key}: found {site['codex']['found']!r}")
        margin = site["margin"]
        if margin["side"] not in ("left", "right") or not margin["beside the line"]:
            raise ValueError(f"{RECHECK}: {key}: unknown margin {margin!r}")
        has, outcome, because = _recheck_mark(site, key)
        if outcome in (AGREES, UNDETERMINED):
            raise ValueError(
                f"{RECHECK}: {key}: outcome {outcome!r} in a marginal qere"
            )
        row.update(
            edition_has=has,
            outcome=outcome,
            undetermined_because=because,
            adjustment=MARGINAL_QERE,
            placement=IN_MARGIN,
            _margin={"band_y": margin["band_y"], "x": margin["x"]},
        )
    if any(r["outcome"] == KETIV for r in rows_by_key.values()):
        raise ValueError(f"{RECHECK}: a ketiv site is not in it")


def _apply_292_2(rows_by_key, folder):
    """Decision 292-2 A: 1 Simanim Tanakh dagesh site of the recheck's Part A agrees with
    the sidecar."""
    record = RECHECK_292_2
    sites = _load(folder, record)["sites recorded as agreeing with the sidecar"]
    if len(sites) != 1:
        raise ValueError(f"{record}: not 1 site")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "simanim-tanakh", record)
        _expect(row, "_full_check_mark", "dot", record)
        _expect(row, "adjustment", TURNED_RECHECKED, record)
        _expect(row, "outcome", DIFFERS, record)
        _expect(row, "edition_has", site["codex_has"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        row.update(
            edition_has=site["sidecar_has"], outcome=AGREES, adjustment=DECISION_292_2
        )


def _apply_koren_qere_293(rows_by_key, folder):
    """koren-qere-293/outcomes.json: 3 Koren sites where Codex could not find the letter
    in the text, found in Koren's marginal qere."""
    record = KOREN_QERE
    sites = _load(folder, record)["sites"]
    if len(sites) != KOREN_QERE_SITES:
        raise ValueError(f"{record}: not {KOREN_QERE_SITES} sites")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "koren", record)
        _expect(row, "_full_check_mark", "shewa", record)
        _expect(row, "outcome", UNDETERMINED, record)
        _expect(row, "undetermined_because", CANNOT_FIND, record)
        _expect(row, "placement", WRONG, record)
        _expect(row, "adjustment", None, record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        # This exporter handles the one place Codex found every marginal qere.
        if site["codex"]["found"] != "beside the line":
            raise ValueError(f"{record}: {key}: found {site['codex']['found']!r}")
        margin = site["margin"]
        if margin["side"] not in ("left", "right") or not margin["beside the line"]:
            raise ValueError(f"{record}: {key}: unknown margin {margin!r}")
        if site["qere_letters"] not in KOREN_QERE_LETTERS:
            raise ValueError(
                f"{record}: {key}: unknown letters {site['qere_letters']!r}"
            )
        adjustment = KOREN_QERE_LETTERS[site["qere_letters"]]
        if adjustment == MARGINAL_QERE_FOUND_HOLAM_MALE and site["letter_number"] < 2:
            raise ValueError(f"{record}: {key}: the site's letter is not after the vav")
        has, outcome, because = _recheck_mark(site, key, record)
        if outcome in (AGREES, UNDETERMINED):
            raise ValueError(f"{record}: {key}: outcome {outcome!r} in a marginal qere")
        row.update(
            edition_has=has,
            outcome=outcome,
            undetermined_because=because,
            adjustment=adjustment,
            placement=IN_MARGIN,
            _margin={"band_y": margin["band_y"], "x": margin["x"]},
        )
    _expect_cannot_find(rows_by_key, CANNOT_FIND_AFTER_KOREN_QERE, record)


def _expect_cannot_find(rows_by_key, count, record):
    cannot_find = sum(
        r["undetermined_because"] == CANNOT_FIND for r in rows_by_key.values()
    )
    if cannot_find != count:
        raise ValueError(
            f"{record}: {cannot_find} sites where Codex cannot find the letter"
        )


def _apply_koren_six_301(rows_by_key, folder):
    """koren-six-301/outcomes.json: decision 301-2 A, 1 Koren site where Codex could not
    find the letter, incomparable with MAM's atom since Koren divides it into two atoms.

    The record also holds Ben's verdict on what Koren has at the site's letter; by decision
    301-2 A the extract does not say it, so this reads none of it, and edition_has stays
    null. The placement stays Codex's."""
    record = KOREN_SIX
    sites = _load(folder, record)["sites"]
    if len(sites) != KOREN_SIX_SITES:
        raise ValueError(f"{record}: not {KOREN_SIX_SITES} site")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "koren", record)
        _expect(row, "_full_check_mark", "shewa", record)
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "scan", site["page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "varika", site["varika"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        _expect(row, "adjustment", None, record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "undetermined_because", before["undetermined_because"], record)
        _expect(row, "placement", before["placed"], record)
        _expect(row, "outcome", UNDETERMINED, record)
        _expect(row, "undetermined_because", CANNOT_FIND, record)
        _expect(row, "placement", WRONG, record)
        if site["outcome"] != INCOMPARABLE:
            raise ValueError(f"{record}: {key}: unknown outcome {site['outcome']!r}")
        if site["incomparable_because"] not in INCOMPARABLE_BECAUSE:
            raise ValueError(
                f"{record}: {key}: unknown reason {site['incomparable_because']!r}"
            )
        if site["edition_has"] is not None or site["undetermined_because"] is not None:
            raise ValueError(f"{record}: {key}: a mark, or a reason it is undetermined")
        row.update(
            outcome=INCOMPARABLE,
            undetermined_because=None,
            incomparable_because=INCOMPARABLE_BECAUSE[site["incomparable_because"]],
            adjustment=DECISION_301_2,
        )
    _expect_cannot_find(rows_by_key, CANNOT_FIND_AFTER_KOREN_SIX, record)


def _shewa_outcome(sidecar_has, edition_has):
    """The outcome of a shewa site, from its two marks, as VOCABULARY defines it."""
    if sidecar_has not in ("vocal", "resting"):
        raise ValueError(f"unknown sidecar mark {sidecar_has!r}")
    if edition_has == sidecar_has:
        return AGREES_SAME
    if edition_has in ("hataf patah", "hataf qamats"):
        return AGREES_DIFFERENT if sidecar_has == "vocal" else DIFFERS
    if edition_has in ("vocal", "resting", "no shewa"):
        return DIFFERS
    raise ValueError(f"unknown edition mark {edition_has!r}")


def _dagesh_outcome(sidecar_has, edition_has):
    """The outcome of a dagesh site, from its two marks, as VOCABULARY defines it."""
    if sidecar_has not in ("hazaq", "qal"):
        raise ValueError(f"unknown sidecar mark {sidecar_has!r}")
    if edition_has == sidecar_has:
        return AGREES
    if edition_has in ("hazaq", "qal", "no dagesh"):
        return DIFFERS
    raise ValueError(f"unknown edition mark {edition_has!r}")


def _mark_outcome(row, edition_has):
    """The outcome of the row's site, from the sidecar's mark and edition_has."""
    if row["mark"] == "shewa":
        return _shewa_outcome(row["sidecar_has"], edition_has)
    if row["mark"] == "dagesh":
        return _dagesh_outcome(row["sidecar_has"], edition_has)
    raise ValueError(f"{row['id']}: unknown mark {row['mark']!r}")


def _apply_koren_atoms_301(rows_by_key, folder):
    """koren-atoms-301/outcomes.json: decision 301-1 A, 2 Koren sites where Codex could not
    find the letter, found on a tile of the atom where Ben's review found it."""
    record = KOREN_ATOMS
    sites = _load(folder, record)["sites"]
    if len(sites) != KOREN_ATOMS_SITES:
        raise ValueError(f"{record}: not {KOREN_ATOMS_SITES} sites")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "koren", record)
        _expect(row, "_full_check_mark", "shewa", record)
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "scan", site["page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "varika", site["varika"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        _expect(row, "adjustment", None, record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "undetermined_because", before["undetermined_because"], record)
        _expect(row, "placement", before["placed"], record)
        _expect(row, "outcome", UNDETERMINED, record)
        _expect(row, "undetermined_because", CANNOT_FIND, record)
        _expect(row, "placement", WRONG, record)
        codex = site["codex"]
        # This exporter handles only a tile that Codex found well placed.
        if codex["placed"] != RIGHT:
            raise ValueError(
                f"{record}: {key}: Codex placed the tile {codex['placed']!r}"
            )
        has, outcome, because = _recheck_mark(site, key, record)
        if codex["own"] != has:
            raise ValueError(
                f"{record}: {key}: Codex has {codex['own']!r}, not {has!r}"
            )
        if outcome != _shewa_outcome(row["sidecar_has"], has):
            raise ValueError(f"{record}: {key}: outcome {outcome!r} for {has!r}")
        x0, y0, x1, y1 = site["box"]
        lx0, lx1 = site["letter_x"]
        if not (x0 <= lx0 < lx1 <= x1 and y0 < y1):
            raise ValueError(f"{record}: {key}: the letter is outside the tile's box")
        row.update(
            edition_has=has,
            outcome=outcome,
            undetermined_because=because,
            adjustment=REVIEW_FOUND,
            placement=BY_REVIEW,
            _review={"box": site["box"], "full_check_line": site["full_check_line"]},
        )
    _expect_cannot_find(rows_by_key, CANNOT_FIND_AFTER, record)
    if any(
        r["edition"] == "koren" and r["undetermined_because"] == CANNOT_FIND
        for r in rows_by_key.values()
    ):
        raise ValueError(f"{record}: a Koren site where Codex cannot find the letter")


_QAMATS = "\N{HEBREW POINT QAMATS}"
_QAMATS_QATAN = "\N{HEBREW POINT QAMATS QATAN}"
# The letter that qamats-304/outcomes.json names as having the qamats.
_QAMATS_LETTERS = {"kaf": "\N{HEBREW LETTER KAF}"}


def _letters(atom):
    return [cluster for cluster in sds.clusters(atom) if sds.is_letter(cluster[0])]


def _apply_qamats_304(rows_by_key, folder):
    """qamats-304/outcomes.json: decision 304-4 C, 2 sites whose shewa differs from the
    sidecar's since each edition has a qamats qatan on the letter before, where MAM's data
    has a plain qamats.

    The outcome stays differs.  What the record says of MAM's atom is checked against it:
    a plain qamats on the letter before the site's, no dagesh ḥazaq at the site's letter in
    the sidecar's distinctions, and a resting shewa there by SDS's rules alone, so that the
    sidecar's vocal shewa is its entry's.  What it says of the editions' qamats is session
    304's, from the scans, and is not checked here."""
    record = QAMATS_304
    sites = _load(folder, record)["sites"]
    if tuple(site["edition"] for site in sites) != QAMATS_304_EDITIONS:
        raise ValueError(f"{record}: not the sites of {QAMATS_304_EDITIONS}")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        if site["id"] != QAMATS_304_ID or key not in rows_by_key:
            raise ValueError(f"{record}: {key}: not a site at {QAMATS_304_ID}")
        row = rows_by_key[key]
        _expect(row, "_full_check_mark", "shewa", record)
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "scan", site["page"], record)
        _expect(row, "printed_page", site["printed_page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "varika", site["varika"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        _expect(row, "adjustment", None, record)
        _expect(row, "differs_because", None, record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "edition_has", before["edition_has"], record)
        _expect(row, "placement", before["placed"], record)
        _expect(row, "outcome", DIFFERS, record)
        _expect(row, "sidecar_has", "vocal", record)
        _expect(row, "edition_has", "resting", record)
        if site["outcome"] != DIFFERS or site["edition_has"] != row["edition_has"]:
            raise ValueError(f"{record}: {key}: an outcome or a mark changed")
        if site["differs_because"] not in DIFFERS_BECAUSE:
            raise ValueError(
                f"{record}: {key}: unknown reason {site['differs_because']!r}"
            )
        qamats = site["qamats"]
        if (qamats["mam_has"], qamats["edition_has"]) != ("qamats", "qamats qatan"):
            raise ValueError(f"{record}: {key}: unknown qamats {qamats!r}")
        if qamats["letter_number"] != row["letter_number"] - 1:
            raise ValueError(f"{record}: {key}: the qamats is not on the letter before")
        before_letter = _letters(row["word"])[qamats["letter_number"] - 1]
        if (
            before_letter[0] != _QAMATS_LETTERS[qamats["letter"]]
            or _QAMATS not in before_letter
            or _QAMATS_QATAN in before_letter
        ):
            raise ValueError(f"{record}: {key}: MAM's atom has no plain qamats there")
        n = row["letter_number"] - 1
        if sds.DAGESH_XAZAQ in _letters(row["sidecar_word"])[n]:
            raise ValueError(f"{record}: {key}: a dagesh ḥazaq at the site's letter")
        if sds.SHEVA_NA in _letters(sds.apply_rules(row["word"]))[n]:
            raise ValueError(f"{record}: {key}: SDS's rules make the shewa vocal")
        row.update(
            differs_because=DIFFERS_BECAUSE[site["differs_because"]],
            adjustment=DECISION_304_4,
        )
    flagged = sum(r["differs_because"] is not None for r in rows_by_key.values())
    if flagged != len(QAMATS_304_EDITIONS):
        raise ValueError(f"{record}: {flagged} sites with a reason they differ")


def _had_crop(row):
    """The crop a row has by the rule that ``_write_crops`` and the page keep: none at
    agreement in the same notation, at the site that decision 301-2 A makes incomparable,
    where the locator did not place the atom, or where Codex could not find the letter.
    """
    if (
        row["outcome"] in NO_CROP
        or row["adjustment"] == DECISION_301_2
        or row["placement"] == NOT_PLACED
        or row["undetermined_because"] == CANNOT_FIND
    ):
        return None
    return f"img/{_crop_name(row)}"


def _apply_bgdkft_306(rows, rows_by_key, folder):
    """bgdkft-306/outcomes.json: decisions 306-1 A and 306-2 A.  Return the rows that stay.

    By 306-1 A every site at a dot in a vav leaves the comparison, since a dot in a vav is
    a shuruq dot or a dagesh ḥazaq and never a dagesh qal: the extract drops its 81 such
    rows, each checked against its state before.  The rows that leave must be exactly the
    rows at a dot outside bet, gimel, dalet, kaf, pe and tav.  By 306-2 A the 2 Simanim
    Tiqqun sites in its qere font, which decision 280-1 A left undetermined, are
    incomparable, with no mark of the edition's."""
    record = BGDKFT_306
    doc = _load(folder, record)
    population = {
        (site["id"], site["letter_number"])
        for site in doc["sites_leaving_the_comparison"]
        if site["letter"] == "vav"
    }
    if len(population) != BGDKFT_306_POPULATION:
        raise ValueError(f"{record}: not {BGDKFT_306_POPULATION} sites in a vav")
    leaving = doc["extract_rows_leaving"]
    if Counter(site["edition"] for site in leaving) != BGDKFT_306_LEAVING:
        raise ValueError(f"{record}: not the rows of {BGDKFT_306_LEAVING}")
    gone = set()
    for site in leaving:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        if (site["id"], site["letter_number"]) not in population:
            raise ValueError(f"{record}: {key}: not a site of the population")
        _expect(row, "_full_check_mark", "dot", record)
        _expect(row, "letter", "vav", record)
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "scan", site["scan"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "undetermined_because", before["undetermined_because"], record)
        _expect(row, "edition_has", before["edition_has"], record)
        if _had_crop(row) != before["crop"]:
            raise ValueError(f"{record}: {key}: had the crop {before['crop']!r}")
        gone.add(key)
    outside = {
        key
        for key, row in rows_by_key.items()
        if row["_full_check_mark"] == "dot"
        and _letters(row["word"])[row["letter_number"] - 1][0] not in sds.BGDKPT
    }
    if outside != gone:
        raise ValueError(f"{record}: the rows leaving are not the rows outside the six")
    cannot_find = sorted(
        key[0]
        for key in gone
        if rows_by_key[key]["undetermined_because"] == CANNOT_FIND
    )
    if tuple(cannot_find) != BGDKFT_306_CANNOT_FIND:
        raise ValueError(f"{record}: Codex cannot find the letter at {cannot_find}")
    for key in gone:
        del rows_by_key[key]
    sites = doc["sites"]
    if len(sites) != BGDKFT_306_SITES:
        raise ValueError(f"{record}: not {BGDKFT_306_SITES} sites")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "simanim-tiqqun", record)
        _expect(row, "_full_check_mark", "dot", record)
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "scan", site["page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        _expect(row, "adjustment", QERE_FONT_DOT, record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "undetermined_because", before["undetermined_because"], record)
        _expect(row, "outcome", UNDETERMINED, record)
        _expect(row, "undetermined_because", QERE_FONT, record)
        if site["outcome"] != INCOMPARABLE:
            raise ValueError(f"{record}: {key}: unknown outcome {site['outcome']!r}")
        if site["incomparable_because"] not in INCOMPARABLE_BECAUSE:
            raise ValueError(
                f"{record}: {key}: unknown reason {site['incomparable_because']!r}"
            )
        if site["edition_has"] is not None or site["undetermined_because"] is not None:
            raise ValueError(f"{record}: {key}: a mark, or a reason it is undetermined")
        row.update(
            outcome=INCOMPARABLE,
            undetermined_because=None,
            incomparable_because=INCOMPARABLE_BECAUSE[site["incomparable_because"]],
            adjustment=DECISION_306_2,
        )
    if any(r["adjustment"] == QERE_FONT_DOT for r in rows_by_key.values()):
        raise ValueError(f"{record}: a site in the qere font is not in it")
    _expect_cannot_find(rows_by_key, CANNOT_FIND_AFTER_BGDKFT, record)
    return [row for row in rows if _site_key(row) not in gone]


def _apply_simanim_atoms_296g(rows_by_key, folder):
    """simanim-atoms-296g/outcomes.json: decision 296-6 A, the 58 sites where Codex could
    not find the letter after the ninth later record, found on a tile of the atom where
    Claude found it.

    The record follows the ninth, whose 306-1 A took the 7 sites at a dot in a vav out
    before Codex saw the tiles, so it is applied after it, to the rows that stay.  Its
    verses name books in English, through SIMANIM_ATOMS_BOOKS."""
    record = SIMANIM_ATOMS
    sites = _load(folder, record)["sites"]
    if Counter(site["edition"] for site in sites) != SIMANIM_ATOMS_SITES:
        raise ValueError(f"{record}: not the sites of {SIMANIM_ATOMS_SITES}")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        if key not in rows_by_key:
            raise ValueError(f"{record}: {key}: not a site the comparison keeps")
        row = rows_by_key[key]
        book, chapter_verse = site["verse"].rsplit(" ", 1)
        if book not in SIMANIM_ATOMS_BOOKS:
            raise ValueError(f"{record}: {key}: unknown book {book!r}")
        if (SIMANIM_ATOMS_BOOKS[book], chapter_verse) != (
            row["book"],
            f"{row['chapter']}:{row['verse']}",
        ):
            raise ValueError(
                f"{record}: {key}: {site['verse']!r} is not the row's verse"
            )
        _expect(row, "atom", site["atom"], record)
        _expect(row, "scan", site["page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "varika", site["varika"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        _expect(row, "adjustment", None, record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "undetermined_because", before["undetermined_because"], record)
        _expect(row, "placement", before["placed"], record)
        _expect(row, "outcome", UNDETERMINED, record)
        _expect(row, "undetermined_because", CANNOT_FIND, record)
        _expect(row, "placement", WRONG, record)
        codex = site["codex"]
        # This exporter handles only a tile that Codex found well placed.
        if codex["placed"] != RIGHT:
            raise ValueError(
                f"{record}: {key}: Codex placed the tile {codex['placed']!r}"
            )
        has, outcome, because = _recheck_mark(site, key, record)
        if codex["own"] != has:
            raise ValueError(
                f"{record}: {key}: Codex has {codex['own']!r}, not {has!r}"
            )
        if outcome != _mark_outcome(row, has):
            raise ValueError(f"{record}: {key}: outcome {outcome!r} for {has!r}")
        x0, y0, x1, y1 = site["box"]
        lx0, lx1 = site["letter_x"]
        if not (x0 <= lx0 < lx1 <= x1 and y0 < y1):
            raise ValueError(f"{record}: {key}: the letter is outside the tile's box")
        row.update(
            edition_has=has,
            outcome=outcome,
            undetermined_because=because,
            adjustment=DECISION_296_6,
            placement=BY_REVIEW,
            _review={"box": site["box"], "full_check_line": site["full_check_line"]},
        )
    _expect_cannot_find(rows_by_key, CANNOT_FIND_AFTER_SIMANIM_ATOMS, record)


def _live_sidecar_words(rows):
    """Each row's atom with the live sidecar's distinctions, by the row's key.

    The atom is found as the check found it (``sample.population``): every entry of the
    live sidecar in a row's verse, from ``sample.sidecar_entries``, is numbered by its
    address with ``sample.atom_number``, and the row's atom takes the entry at its number
    whose folded form is the row's word, or, with none, SDS's rules, as ``key.json`` does at
    an atom with a varika and no entry.  Where a template stores the atom in two
    parameters, the sidecar has an entry at each, and the two must agree.  Numbering by
    the atom, not by the address that ``key.json`` gives, lets a Wikisource refresh move
    an entry, as the sidecar's entries move, without a false change here."""
    verses = {(row["book"], row["chapter"], row["verse"]) for row in rows}
    texts = word_locator.Texts()
    forms = defaultdict(set)
    for entry in sample.sidecar_entries():
        verse = entry["book"], entry["chapter"], entry["verse"]
        if verse not in verses:
            continue
        atom, why = sample.atom_number(texts, entry)
        if why:
            raise ValueError(
                f"{verse}: the live sidecar's entry at path {entry['path']} offset"
                f" {entry['offset']}: {why}"
            )
        forms[(*verse, atom)].add(entry["form"])
    live = {}
    for row in rows:
        here = {
            form
            for form in forms[row["book"], row["chapter"], row["verse"], row["atom"]]
            if sds.fold(form) == row["word"]
        }
        if len(here) > 1:
            raise ValueError(f"{row['id']}: the live sidecar has two forms of the atom")
        live[_site_key(row)] = here.pop() if here else sds.apply_rules(row["word"])
    return live


def _apply_sidecar_changes(rows_by_key, folder, live):
    """sidecar-changes-311/outcomes.json: decision 311-1 A, each change to the sidecar since
    the check at an atom the comparison keeps; then every row checked against the live
    sidecar.

    Each line is a site: the decision behind the change, and the site's state before it
    and after.  The row takes the atom with the live sidecar's distinctions, which must be
    the line's, and its mark there; the outcome is worked out again from the edition's
    mark, which does not change.  This exporter applies only a change that deleted the
    atom's entry, at a site with the edition's mark and no earlier adjustment, so at
    Jeremiah 37:1 a change to the entry would raise here until the eighth record,
    ``qamats-304/outcomes.json``, changes with it.  A row whose atom the live sidecar has
    changed, with no line in the record, raises: the change takes a line, with its
    decision, in the same change as the sidecar's."""
    record = SIDECAR_CHANGES
    listed = set()
    for site in _load(folder, record)["sites"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        if key not in rows_by_key or key in listed:
            raise ValueError(
                f"{record}: {key}: not a site the comparison keeps, or twice"
            )
        row = rows_by_key[key]
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "atom", site["atom"], record)
        _expect(row, "scan", site["page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "varika", site["varika"], record)
        _expect(row, "adjustment", None, record)
        _expect(row, "differs_because", None, record)
        if site["decision"] not in SIDECAR_CHANGED_BY:
            raise ValueError(f"{record}: {key}: unknown decision {site['decision']!r}")
        if site["change"] != ENTRY_DELETED:
            raise ValueError(f"{record}: {key}: unknown change {site['change']!r}")
        before, after = site["before"], site["after"]
        for field in ("sidecar_word", "sidecar_has", "edition_has", "outcome"):
            _expect(row, field, before[field], record)
        if row["edition_has"] is None:
            raise ValueError(f"{record}: {key}: a site with no mark of the edition's")
        if site["entry"]["form"] != before["sidecar_word"]:
            raise ValueError(
                f"{record}: {key}: the deleted entry is not the atom before"
            )
        if after["sidecar_word"] != live[key]:
            raise ValueError(
                f"{record}: {key}: the live sidecar has {live[key]!r} at the atom, not"
                f" {after['sidecar_word']!r}"
            )
        if after["sidecar_word"] != sds.apply_rules(row["word"]):
            raise ValueError(f"{record}: {key}: an entry is still at the atom")
        row["sidecar_word"] = after["sidecar_word"]
        row["sidecar_has"] = _sidecar_mark(row)
        _expect(row, "sidecar_has", after["sidecar_has"], record)
        outcome = _mark_outcome(row, row["edition_has"])
        if outcome != after["outcome"]:
            raise ValueError(f"{record}: {key}: outcome {outcome!r}, not the record's")
        row.update(outcome=outcome, adjustment=SIDECAR_CHANGED_BY[site["decision"]])
        listed.add(key)
    for key, row in rows_by_key.items():
        if row["sidecar_word"] != live[key]:
            raise ValueError(
                f"{row['id']} {row['edition']} letter {row['letter_number']}: the live"
                f" sidecar has {live[key]!r} at the atom, not {row['sidecar_word']!r},"
                f" and {record} has no line for it; add one, with the decision that"
                " changed the sidecar"
            )


def _placements(folder):
    """(id, edition) -> the locator's record of the word, from the run Codex looked at."""
    out = {}
    turned = {}
    for rel, target in (
        ("confirm/results.json", out),
        ("turned-17/results.json", turned),
    ):
        doc = _load(folder, rel)
        rotations = {
            (p["edition"], p["page"]): p["rotation_clockwise"] for p in doc["pages"]
        }
        for result in doc["results"]:
            key = result["id"], result["edition"]
            if key in target:
                raise ValueError(f"{rel}: two results for {key}")
            result["rotation_clockwise"] = rotations[result["edition"], result["page"]]
            target[key] = result
    return out, turned


def _with_places(rows, folder):
    """Each row's line and the locator's word record for its crop, or None."""
    placed, turned = _placements(folder)
    for row in rows:
        source = turned if row["_upside_down"] else placed
        result = source.get((row["id"], row["edition"]))
        if result is not None and result["page"] != row["scan"]:
            raise ValueError(f"{row['id']}: the run's page is not the row's")
        if row["_margin"] is not None and (result is None or not result["located"]):
            raise ValueError(f"{row['id']}: a marginal qere beside no located ketiv")
        if result is None or not result["located"]:
            if row["placement"] not in (NOT_PLACED, UNCONFIRMED):
                raise ValueError(f"{row['id']} {row['edition']}: a tile with no box")
            row["line"] = None
            row["_place"] = None
            continue
        [read] = [
            s for s in result["sites"] if s["letter_number"] == row["letter_number"]
        ]
        row["line"] = result["line"]
        if row["_review"] is not None:
            if row["_review"]["full_check_line"] != result["line"]:
                raise ValueError(
                    f"{row['id']}: the review's record of the line differs"
                )
            if not _same_line(row["_review"]["box"], result["box"]):
                row["line"] = None  # the review found the atom off the locator's line
        row["_place"] = {
            "box": result["box"],
            "rotation_clockwise": result["rotation_clockwise"],
            "letter_x": read.get("letter_x"),
        }


def _same_line(box, other):
    """Whether two boxes overlap in height by SAME_LINE_OVERLAP of the shorter's."""
    overlap = min(box[3], other[3]) - max(box[1], other[1])
    shorter = min(box[3] - box[1], other[3] - other[1])
    return overlap >= SAME_LINE_OVERLAP * shorter


def _crop_name(row):
    short = {"koren": "kor", "simanim-tanakh": "stn", "simanim-tiqqun": "stq"}
    return f"{short[row['edition']]}-{row['id']}-{row['letter_number']}.jpg"


def _cut(gray, em, place, bar):
    x0, y0, x1, y1 = place["box"]
    mx = int((MARGIN_EM if bar else WIDE_MARGIN_EM) * em)
    cx0, cx1 = max(0, x0 - mx), min(gray.shape[1], x1 + mx)
    cy0, cy1 = max(0, y0), min(gray.shape[0], y1)
    crop = Image.fromarray(gray[cy0:cy1, cx0:cx1]).convert("RGB")
    out = Image.new("RGB", (crop.width, crop.height + BAR_H), "white")
    out.paste(crop, (0, BAR_H))
    if bar:
        lx0, lx1 = place["letter_x"]
        ImageDraw.Draw(out).rectangle([lx0 - cx0, 0, lx1 - cx0, BAR_H - 3], fill=RED)
    return out


def _cut_margin(gray, margin):
    """The margin's strip of the band, under a blank strip as high as a bar's."""
    x0, x1 = margin["x"]
    y0, y1 = margin["band_y"]
    crop = Image.fromarray(gray[y0:y1, x0:x1]).convert("RGB")
    out = Image.new("RGB", (crop.width, crop.height + BAR_H), "white")
    out.paste(crop, (0, BAR_H))
    return out


def _write_crops(rows, img_dir, folder):
    """Cut each row's crop, page by page, and remove any other crop in img_dir."""
    pages_em = {}
    for rel in ("confirm/results.json", "turned-17/results.json"):
        for p in _load(folder, rel)["pages"]:
            pages_em[rel, p["edition"], p["page"]] = p["em"]
    todo = {}
    for row in rows:
        row["crop"] = None
        if row["outcome"] in NO_CROP or row["_place"] is None:
            continue
        if row["outcome"] == INCOMPARABLE:
            if row["adjustment"] not in INCOMPARABLE_BY:
                raise ValueError(f"{row['id']}: incomparable by no known decision")
            if row["adjustment"] == DECISION_301_2:
                # Decision 301-2 A: the extract does not say what the edition has there.
                continue
            # Decision 306-2 A: Codex found the letter, and the crop shows the atom in the
            # qere font.
        if row["placement"] == BY_REVIEW:
            # The locator's box is off the atom; this exporter cuts no crop elsewhere.
            raise ValueError(f"{row['id']}: a site found by review wants a crop")
        if row["undetermined_because"] == CANNOT_FIND:
            if row["placement"] != WRONG:
                raise ValueError(f"{row['id']}: Codex cannot find a well-placed letter")
            continue
        place = row["_place"]
        key = row["edition"], row["scan"], place["rotation_clockwise"]
        todo.setdefault(key, []).append(row)
    img_dir.mkdir(parents=True, exist_ok=True)
    names = set()
    for (edition, scan, rotation), page_rows in sorted(todo.items()):
        gray = word_locator.load_page(edition, scan, rotation)
        run = (
            "turned-17/results.json"
            if page_rows[0]["_upside_down"]
            else "confirm/results.json"
        )
        em = pages_em[run, edition, scan]
        for row in page_rows:
            name = _crop_name(row)
            if row["_margin"] is not None:
                # The recheck's tiles were cut from the scan as stored.
                if rotation != 0:
                    raise ValueError(f"{row['id']}: a marginal qere on a turned scan")
                crop = _cut_margin(gray, row["_margin"])
            else:
                bar = (
                    row["placement"] == RIGHT and row["_place"]["letter_x"] is not None
                )
                crop = _cut(gray, em, row["_place"], bar)
            crop.save(img_dir / name, quality=JPEG_QUALITY, optimize=True)
            row["crop"] = f"img/{name}"
            names.add(name)
    for old in img_dir.iterdir():
        if old.name not in names:
            old.unlink()
    return len(names)


def _order(row):
    return (
        bib_locales.get_bknu(row["book"]),
        row["chapter"],
        row["verse"],
        row["atom"],
        row["letter_number"],
        EDITIONS.index(row["edition"]),
    )


FIELDS = (
    "id",
    "book",
    "chapter",
    "verse",
    "atom",
    "word",
    "sidecar_word",
    "letter_number",
    "letter",
    "mark",
    "varika",
    "edition",
    "scan",
    "printed_page",
    "line",
    "placement",
    "sidecar_has",
    "edition_has",
    "outcome",
    "undetermined_because",
    "incomparable_because",
    "differs_because",
    "adjustment",
    "crop",
)

DESCRIPTION = (
    "The full check of the Sheva-dagesh sidecar against Koren, the Simanim Tanakh and the"
    " Simanim Tiqqun: one row for each of the 1,521 chosen sites that the comparison keeps,"
    " a letter of one of MAM's atoms in one edition, with what Codex found the edition has"
    " there, blind, on its scan, and the outcome, after the eleven later records that change"
    " it. The sidecar's side is the sidecar as it is now: the last record carries each"
    " change to the sidecar since the check at an atom compared here, with the decision"
    " that made it. A dagesh is compared only in bet, gimel, dalet, kaf, pe and tav, the letters where"
    " a dagesh qal stands, so the 81 chosen sites at a dot in a vav, which is a shuruq dot"
    " or a dagesh ḥazaq, have no row. Where the edition's"
    " text cannot be compared with MAM's atom, the outcome is incomparable, and the row"
    " gives the reason and no mark of the edition's. Where the edition's shewa differs from"
    " the sidecar's because of another difference between the edition and MAM's atom, such"
    " as a qamats qatan where MAM's data has a plain qamats, the outcome is still differs,"
    " and differs_because gives the reason. Written by"
    " py/main_sd_editions.py export-comparison from MAM-private's"
    " shadow/Sheva-dagesh-sidecar/full-check-2026-12-16/, which holds the scans' crops and"
    " the agents' records."
)

VOCABULARY = {
    "id": "the full check's id for MAM's atom",
    "atom": "the atom's place in its verse, counting MAM's atoms split on spaces and maqaf, from 1",
    "word": (
        "MAM's atom, its letters and its points, meteg and varika among them, but not"
        " its accents, as the sidecar records it with its distinctions folded to ordinary"
        " shewa and dagesh, in MAM-normal mark order"
    ),
    "sidecar_word": (
        "word with the sidecar's distinctions, as the check recorded them or, where the"
        " sidecar has changed at the atom since, as it has them now, in the sidecar's"
        " own notation: HEBREW POINT SHEVA NA MUDGASH (U+05C8) in place of each vocal"
        " shewa and HEBREW POINT DAGESH HAZAQ MUDGASH (U+05C9) in place of each dagesh"
        " ḥazaq; from the sidecar's entry for the atom, or, at an atom with no entry,"
        " from the rules of SDS, the sidecar's decoder"
    ),
    "letter_number": "the site's letter, counting the atom's letters from 1",
    "mark": (
        "shewa or dagesh; Koren was compared at shewa marks only, and a dagesh only in bet,"
        " gimel, dalet, kaf, pe or tav"
    ),
    "varika": (
        "whether the site's letter has a varika; there the sidecar's side is a vocal"
        " shewa, by the rule that a shewa with a varika is vocal (decision 263-1 B)"
    ),
    "scan": "the scan's file name in the edition's folder of scans",
    "printed_page": "the edition's own page number; the Simanim Tiqqun's scans have none",
    "line": (
        "the line of the scan on which the locator placed the atom, or null; null also"
        " where a review found the atom off that line"
    ),
    "placement": {
        RIGHT: "Codex found the locator's placement of the site's letter right",
        WRONG: "Codex found it wrong and looked for the letter nearby",
        UNSURE: "Codex was unsure of it",
        NOT_PLACED: "the locator did not place the atom; Codex found it on the scan",
        UNCONFIRMED: "on a turned page; no agent has looked at the placement",
        IN_MARGIN: (
            "a site in a qere that Koren has, pointed, in its margin beside the line where"
            " the locator placed the ketiv; Codex found the letter there"
        ),
        BY_REVIEW: (
            "the locator's box was off the atom, and Codex could not find the letter there;"
            " in Ben's review of the sites where Codex could not find the letter, Ben"
            " (koren-atoms-301/outcomes.json) or Claude"
            " (simanim-atoms-296g/outcomes.json) found the atom, and Codex found the"
            " letter on a tile of the atom there; the adjustment says which"
        ),
    },
    "sidecar_has": "the sidecar's mark: vocal or resting, a shewa; hazaq or qal, a dagesh",
    "edition_has": (
        "the edition's mark as Codex found it: vocal, resting, hataf patah, hataf qamats or"
        " no shewa; hazaq, qal or no dagesh; null where undetermined or incomparable"
    ),
    "outcome": {
        AGREES_SAME: "a shewa where the edition has the sidecar's vocal or resting shewa",
        AGREES_DIFFERENT: (
            "a shewa where the edition has a ḥataf and the sidecar a vocal shewa, by Ben's"
            " ruling of 2026-12-16 that a ḥataf is a notation for a vocal shewa"
        ),
        AGREES: "a dagesh where the edition has the sidecar's dagesh",
        DIFFERS: (
            "any other combination of the two marks; where the difference flows from another"
            " difference between the edition and MAM's atom, differs_because says how"
        ),
        UNDETERMINED: "what the edition has is not known",
        INCOMPARABLE: (
            "the edition's text cannot be compared with MAM's atom at the site, for the"
            " reason incomparable_because gives; the extract gives no mark of the"
            " edition's there"
        ),
    },
    "undetermined_because": [CANNOT_FIND, WAS_UPSIDE_DOWN, QERE_FONT],
    "incomparable_because": list(INCOMPARABLE_BECAUSE.values()),
    "differs_because": list(DIFFERS_BECAUSE.values()),
    "adjustment": {
        TURNED_CONFIRMED: (
            "on a page scanned upside down and then turned; Codex confirmed the site on the"
            " turned scan (turned-17/outcomes.json)"
        ),
        TURNED_UNCONFIRMED: (
            "on a page scanned upside down and then turned; the tools agree with the"
            " sidecar on the turned scan, but no agent has confirmed it"
        ),
        DECISION_281_1: (
            "decision 281-1 A: the scan has the edition's dagesh ḥazaq square at the site's"
            " letter, which the reader and Codex's tile missed"
        ),
        SMALLER_TYPE: (
            "decision 280-1 A: in smaller type; Codex confirmed it again, with no change"
        ),
        QERE_FONT_DOT: (
            "decision 280-1 A: in the Simanim Tiqqun's qere font, which has one size of"
            " dagesh"
        ),
        TURNED_RECHECKED: (
            "on a page scanned upside down and then turned; Codex confirmed the site on the"
            " turned scan in a later recheck (recheck-289/outcomes.json)"
        ),
        MARGINAL_QERE: (
            "first recorded as the ketiv's letters, from Koren's text; Codex found the mark"
            " in the qere that Koren has, pointed, in its margin (recheck-289/outcomes.json)"
        ),
        DECISION_292_2: (
            "decision 292-2 A: on a page scanned upside down and then turned; Codex found a"
            " dagesh qal on the turned scan in a later recheck, but the scan has the"
            " edition's dagesh ḥazaq square at the site's letter"
            " (recheck-289/decision-292-2.json)"
        ),
        MARGINAL_QERE_FOUND: (
            "first recorded as undetermined, since Codex could not find the letter in"
            " Koren's text, which has the accented ketiv; Codex found the mark in the qere"
            " that Koren has, pointed, in its outer margin (koren-qere-293/outcomes.json)"
        ),
        MARGINAL_QERE_FOUND_HOLAM_MALE: (
            "as marginal-qere-found, where Koren's qere also has a vav after its first"
            " letter, a ḥolam male where MAM's atom has a ḥolam ḥaser, so the site's letter"
            " is one place later in Koren's qere than letter_number, which counts MAM's"
            " atom's letters"
        ),
        DECISION_301_2: (
            "decision 301-2 A: first recorded as undetermined, since Codex could not find"
            " the letter; Koren divides MAM's atom into two atoms there, so the site is"
            " incomparable; the extract does not say what Koren has there, since Codex did"
            " not find the letter, and has no crop (koren-six-301/outcomes.json)"
        ),
        REVIEW_FOUND: (
            "decision 301-1 A: first recorded as undetermined, since the locator's box was"
            " off the atom and Codex could not find the letter; Codex found the mark, blind,"
            " on a tile of the atom where Ben's review found it"
            " (koren-atoms-301/outcomes.json)"
        ),
        DECISION_304_4: (
            "decision 304-4 C: the outcome stays differs, with the reason that"
            " differs_because gives; the sidecar's vocal shewa is its entry's, which stays,"
            " and SDS's rules alone give the shewa resting (qamats-304/outcomes.json)"
        ),
        DECISION_306_2: (
            "decision 306-2 A: first recorded as undetermined, by decision 280-1 A, since"
            " the Simanim Tiqqun has the atom in its qere font, which has one size of"
            " dagesh; the site is incomparable, and the extract gives no mark of the"
            " edition's there (bgdkft-306/outcomes.json)"
        ),
        DECISION_296_6: (
            "decision 296-6 A: first recorded as undetermined, since the locator's box was"
            " off the atom and Codex could not find the letter; in Ben's review of those"
            " sites, Claude found the atom on the scan, by OCR checked by eye or by eye,"
            " and Codex found the mark, blind, on a tile of the atom there"
            " (simanim-atoms-296g/outcomes.json)"
        ),
        DECISION_282_2: (
            "decision 282-2 B of 2026-12-17: first recorded as differing, with the vocal"
            " shewa that the sidecar's entry for the atom gave; the entry has since left"
            " the sidecar, whose rules give a resting shewa"
            " (sidecar-changes-311/outcomes.json)"
        ),
        DECISION_304_5: (
            "decision 304-5 A of 2026-12-18: first recorded as differing, with the vocal"
            " shewa that the sidecar's entry for the atom gave; the entry has since left"
            " the sidecar, whose rules give a resting shewa"
            " (sidecar-changes-311/outcomes.json)"
        ),
    },
    "crop": (
        "the crop of the scan beside the page, or null; at a site in Koren's marginal"
        " qere, a crop of that margin beside the line"
    ),
}


def export():
    """Write the extract and the crops; return a summary of what was written."""
    folder = pilot.sidecar_shadow() / FULL_CHECK
    rows = _base_rows(folder)
    if len(rows) != sum(SITES_BY_EDITION.values()):
        raise ValueError(f"{len(rows)} sites")
    rows_by_key = _by_key(rows)
    _apply_turned(rows_by_key, folder)
    _apply_281_1(rows_by_key, folder)
    _apply_280_1(rows_by_key, folder)
    _apply_recheck_289(rows_by_key, folder)
    _apply_292_2(rows_by_key, folder)
    _apply_koren_qere_293(rows_by_key, folder)
    _apply_koren_six_301(rows_by_key, folder)
    _apply_koren_atoms_301(rows_by_key, folder)
    _apply_qamats_304(rows_by_key, folder)
    rows = _apply_bgdkft_306(rows, rows_by_key, folder)
    _apply_simanim_atoms_296g(rows_by_key, folder)
    _apply_sidecar_changes(rows_by_key, folder, _live_sidecar_words(rows))
    for row in rows:
        if row["outcome"] not in OUTCOMES:
            raise ValueError(f"{row['id']}: unknown outcome {row['outcome']!r}")
        has = _sidecar_mark(row)
        if has != row["sidecar_has"]:
            raise ValueError(
                f"{row['id']}: the atom with the sidecar's distinctions has {has} at the"
                " site's letter"
            )
        if (row["outcome"] == INCOMPARABLE) != (row["adjustment"] in INCOMPARABLE_BY):
            raise ValueError(f"{row['id']}: incomparable by no known decision")
        if (row["placement"] == BY_REVIEW) != (row["adjustment"] in REVIEW_FOUND_BY):
            raise ValueError(f"{row['id']}: found by review by no known record")
        flagged = row["differs_because"] is not None
        if flagged != (row["adjustment"] == DECISION_304_4):
            raise ValueError(f"{row['id']}: a reason it differs by no known decision")
        if flagged and (row["outcome"] != DIFFERS or row["mark"] != "shewa"):
            raise ValueError(f"{row['id']}: a reason it differs at no shewa difference")
        if (row["outcome"] == UNDETERMINED) != (
            row["undetermined_because"] is not None
        ):
            if row["undetermined_because"] is None:
                raise ValueError(f"{row['id']}: undetermined with no reason")
            raise ValueError(f"{row['id']}: a reason with no undetermined outcome")
        if (row["outcome"] == INCOMPARABLE) != (
            row["incomparable_because"] is not None
        ):
            if row["incomparable_because"] is None:
                raise ValueError(f"{row['id']}: incomparable with no reason")
            raise ValueError(f"{row['id']}: a reason with no incomparable outcome")
        if row["outcome"] == INCOMPARABLE and row["edition_has"] is not None:
            raise ValueError(f"{row['id']}: an incomparable site with a mark")
    for edition, count in SITES_KEPT_BY_EDITION.items():
        if sum(r["edition"] == edition for r in rows) != count:
            raise ValueError(f"{edition}: not {count} sites")
    if len(rows) != sum(SITES_KEPT_BY_EDITION.values()):
        raise ValueError(f"{len(rows)} sites kept")
    _with_places(rows, folder)
    study = paths.repo_root() / page.DIRECTORY
    crops = _write_crops(rows, study / "img", folder)
    rows.sort(key=_order)
    doc = provenance.with_json_provenance(
        {
            "description": DESCRIPTION,
            "vocabulary": VOCABULARY,
            "sites": [{k: row[k] for k in FIELDS} for row in rows],
        },
        __file__,
    )
    target = study / page.SITES_FILE
    target.write_text(
        json.dumps(doc, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    rendered = page.render(
        study, generated_comment=provenance.generated_html_comment(page.__file__)
    )
    subsets = page.render_subsets(
        study,
        paths.repo_root() / "gh-pages" / page.SUBSETS_DIRECTORY,
        generated_comment=provenance.generated_html_comment(page.__file__),
    )
    return {
        "sites": len(rows),
        "crops": crops,
        "extract": str(target),
        "page": rendered,
        "subsets": subsets,
    }
