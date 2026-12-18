"""Find a word's box on a scanned page of Koren, the Simanim Tanakh or the Simanim Tiqqun.

The scan-pages index (``in/scan-pages/<edition>.json``) says which atoms a page holds. This
module finds the page's runs of ink (``geometry``) and aligns them with those atoms by
dynamic programming, using each atom's predicted width from its letters. A page in two
columns is read across each line (``geometry.text_column``). A maqaf compound is set as
one run of ink, so its box is split between its atoms at the emptiest columns near the
predicted cut, leaving the maqaf in neither. Within a word's box, its letters are found
from the empty columns between them where they can be, and from their widths otherwise
(``letter_ranges``).

No OCR is used: none is installed on the machine where these tools were built.

Each located word carries flags for the confirming agent: the box's width differs from the
prediction by more than a quarter, the word's line had a wide piece of ink left unmatched
or an atom of MAM's left unplaced, or the word was merged with its neighbour although no
maqaf joins them. In the first pilot, the one misplaced word (Ezekiel 36:32 in the
Simanim Tiqqun, where the Tiqqun has a word that MAM's atoms lack) was on such a line.
Every word on a page whose alignment cost per atom is far above its edition's typical cost
(``FAR_ABOVE``) carries a flag too, as does the page's record: in the full check of
2026-12-16, each page scanned upside down had such a cost.

In the Simanim Tanakh's Psalms, the boxes were off their words at lines holding only the
two words הללו יה, which the line finder dropped, and on printed page 1097, in Psalm 119,
where it dropped five lines; and most boxes of the divine name יה were flagged, since the
edition has its he about twice as wide as an ordinary he. Ben chose a targeted change on
2026-12-18, his 296-7 A. So for the Simanim Tanakh alone the line finder keeps those lines
below the ruled line under the running head (``RESCUE_LINES``, ``geometry.text_lines``),
and the alignment expects the wide he (``WIDE_HE_OF_YAH``). Koren and the Simanim Tiqqun
are located as before.

At a ketiv/qere the scan-pages index spells the slot as the qere (``scan_pages.text``), but
Koren's text has the accented ketiv, Ben's term: the ketiv's letters with their accents and
no vowel points. Koren has the pointed qere in the page's outer margin, which this module
never reads. So a Koren box at a ketiv/qere frames the accented ketiv, never the pointed
qere. Since the box's predicted width comes from the qere's letters, such a box is flagged
more often: in the full check, with its 17 turned pages rerun, 138 of the 995 boxes at an
ordinary ketiv/qere, against 7,609 of Koren's 297,871 boxes. Where Koren's text has the
ketiv's letters with the qere's points instead, as at each ketiv/qere in MAM's
mater-lectionis template (``template_names.TRIVIAL_QERE``), the box frames that word.
Item 7 of the ``verse-links`` skill's "Showing a verse or word in Ben's scanned editions"
says where Koren has the marginal qere. Ben asked for this on 2026-12-17, answering session
289's decision 289-6: "the hi-res indexing needs to be clear, if it has only indexed the
Koren body text, that what it has indexed, in k/q cases, is the accented ketiv, not the
pointed qere". Answering session 293's decision 293-2 later that day, Ben chose that no
Koren box be redone and the marginal qere not be boxed: "293-2 A, redo nothing". At the five
ketiv/qere that session 295b looked at, the Simanim Tanakh's text has the pointed qere, which
the box frames, with the ketiv's letters unpointed in gray beside it, which no box frames
(doc/scan-pages.md, "Word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun",
section 11). Nobody has looked at its other ketiv/qere, or at the Simanim Tiqqun's.
"""

import math
import time

import numpy as np
from PIL import Image

from mb_cmn import bib_locales
from phonetic_mam import mam_projection
from scan_pages import editions
from scan_pages import index_io
from scan_pages import text as sptext
from sd_editions import geometry

Image.MAX_IMAGE_PIXELS = None

# Widths of the letters relative to an alef, measured by eye on the three editions in
# session 258; only their proportions matter, since the page's own em is fitted.
REL_W = {
    "\N{HEBREW LETTER ALEF}": 1.0,
    "\N{HEBREW LETTER BET}": 1.0,
    "\N{HEBREW LETTER GIMEL}": 0.65,
    "\N{HEBREW LETTER DALET}": 0.95,
    "\N{HEBREW LETTER HE}": 1.0,
    "\N{HEBREW LETTER VAV}": 0.45,
    "\N{HEBREW LETTER ZAYIN}": 0.5,
    "\N{HEBREW LETTER HET}": 1.0,
    "\N{HEBREW LETTER TET}": 1.0,
    "\N{HEBREW LETTER YOD}": 0.45,
    "\N{HEBREW LETTER FINAL KAF}": 0.95,
    "\N{HEBREW LETTER KAF}": 0.9,
    "\N{HEBREW LETTER LAMED}": 0.95,
    "\N{HEBREW LETTER FINAL MEM}": 1.0,
    "\N{HEBREW LETTER MEM}": 1.0,
    "\N{HEBREW LETTER FINAL NUN}": 0.45,
    "\N{HEBREW LETTER NUN}": 0.65,
    "\N{HEBREW LETTER SAMEKH}": 1.0,
    "\N{HEBREW LETTER AYIN}": 1.0,
    "\N{HEBREW LETTER FINAL PE}": 0.95,
    "\N{HEBREW LETTER PE}": 0.95,
    "\N{HEBREW LETTER FINAL TSADI}": 0.95,
    "\N{HEBREW LETTER TSADI}": 0.95,
    "\N{HEBREW LETTER QOF}": 1.0,
    "\N{HEBREW LETTER RESH}": 0.95,
    "\N{HEBREW LETTER SHIN}": 1.1,
    "\N{HEBREW LETTER TAV}": 1.05,
}
LETTER_GAP = 0.12  # the space between two letters of a word, in ems
MAQAF_W = 0.55  # a maqaf with its side bearings, in ems
EDITIONS = (editions.KOREN, editions.SIMANIM_TANAKH, editions.SIMANIM_TIQQUN)
# The Simanim Tanakh has the he of the divine name יה, alone or after a bet, about twice
# as wide as an ordinary he: in 150:6, at the end of Psalms, 2.54 ems for the yod, the
# he and the space between them. Session 296e found it in every יה it looked at; session
# 295d found it at Exodus 15:2, Isaiah 26:4 and Psalms 68:5. Before Ben's 296-7 A of
# 2026-12-18, 36 of the locator's 42 boxes of יה in that edition were flagged. The
# edition's width of that he, in ems, for the atoms whose letters are these.
WIDE_HE_OF_YAH = {editions.SIMANIM_TANAKH: 2.0}
YAH_ATOMS = (
    "\N{HEBREW LETTER YOD}\N{HEBREW LETTER HE}",
    "\N{HEBREW LETTER BET}\N{HEBREW LETTER YOD}\N{HEBREW LETTER HE}",
)
# The editions whose line finder keeps the lines that Ben's 296-7 A was about
# (``geometry.text_lines``, ``rescue``).
RESCUE_LINES = (editions.SIMANIM_TANAKH,)


# How far below the letters' band a word's box reaches, as a share of the space between
# lines: as far as the mark reader looks for a shewa, so that a tile shows every mark the
# reader measured. Session 258 had 0.55, which cut off a shewa's lower dot at 2 Kings 7:8
# in Koren.
BELOW = 0.75
# A boundary that the letters' widths predict moves to an empty run of columns within
# this many ems of it.
SNAP_EM = 0.25
# A maqaf compound is cut in the rows of the letters' band below this share of it, which
# the maqaf does not reach.
BELOW_MAQAF = 0.45
# The page's letter height is measured in this many of its words, taken evenly.
LETTER_SAMPLE = 15
# Each edition's typical alignment cost per atom of a page: the median over the pages of the
# full check of 2026-12-16 (session 267), whose median costs per atom were 0.188 in Koren,
# 0.166 in the Simanim Tanakh and 0.369 in the Simanim Tiqqun.
TYPICAL_COST = {
    editions.KOREN: 0.19,
    editions.SIMANIM_TANAKH: 0.17,
    editions.SIMANIM_TIQQUN: 0.37,
}
# A page whose cost per atom is this many times its edition's typical cost gets a flag on
# every word placed on it. In the full check, each of the 17 pages scanned upside down was
# at 9.8 times or more. Eight upright pages were at 5.2 to 18.1 times: three that end a
# book with one or two lines, two of Psalm 119 in the Simanim Tanakh and three of Koren.
# Every other page was under 4.8 times.
FAR_ABOVE = 5.0


def atom_em(letters, edition=None):
    """An atom's predicted width in ems in ``edition``, or in no edition in particular."""
    ems = [REL_W[ch] for ch in letters]
    if edition in WIDE_HE_OF_YAH and letters in YAH_ATOMS:
        ems[-1] = WIDE_HE_OF_YAH[edition]
    return sum(ems) + LETTER_GAP * (len(letters) - 1)


def letter_range(letters, number, x0, x1):
    """The x-range of the word's letter ``number`` (from 1, right to left) in its box,
    predicted from the letters' widths alone."""
    ems = [REL_W[ch] for ch in letters]
    scale = (x1 - x0) / (sum(ems) + LETTER_GAP * (len(ems) - 1))
    right = x1 - (sum(ems[: number - 1]) + LETTER_GAP * (number - 1)) * scale
    return right - ems[number - 1] * scale, right


def _letter_ink(gray, band, x0, x1, em):
    """Columns x0..x1 of the letters' band, counting only ink that is not a dot.

    A dot (a dagesh, a mappiq, a holam, or the Simanim editions' dot left of a vav) can
    stand between two letters and fill the space between them; a yod is taller than any.
    """
    lo, hi = band
    crop = gray[lo : hi + 1, x0:x1] < geometry.INK
    for c in geometry.components(crop):
        w, h = c["x1"] - c["x0"], c["y1"] - c["y0"]
        if w <= 0.4 * em and h <= 0.4 * em and h <= 0.35 * (hi - lo + 1):
            crop[c["pts"][:, 0], c["pts"][:, 1]] = False
    return crop.sum(axis=0)


def letter_ranges(gray, band, x0, x1, letters, em):
    """Return each letter's x-range in a word's box, right to left, and how it was found.

    Letters are separated by columns with no ink but dots (``_letter_ink``). When the
    word's ink has exactly one such run fewer than it has letters, the runs are the
    letters' boundaries ("gaps"). Otherwise each boundary that the letters' widths
    predict moves to the nearest run within ``SNAP_EM`` of it, if there is one
    ("widths"). In session 258's model, by widths alone, the red bar drifted toward a
    maqaf before the word and could miss a narrow letter such as a vav or a zayin.
    """
    profile = _letter_ink(gray, band, x0, x1, em)
    inked = np.nonzero(profile)[0]
    if not len(inked):
        return [letter_range(letters, k, x0, x1) for k in range(1, len(letters) + 1)], (
            "widths"
        )
    left, right = x0 + int(inked[0]), x0 + int(inked[-1]) + 1
    gaps = [
        (x0 + a, x0 + b)
        for a, b in geometry.runs(profile == 0)
        if x0 + a > left and x0 + b < right
    ]
    gaps.reverse()  # right to left, as the letters run
    n = len(letters)
    if len(gaps) == n - 1:
        edges = [right] + [e for gap in gaps for e in (gap[1], gap[0])] + [left]
        return [(edges[2 * k + 1], edges[2 * k]) for k in range(n)], "gaps"
    ranges = [letter_range(letters, k, left, right) for k in range(1, n + 1)]
    edges, previous = [right], right
    for k in range(n - 1):
        cut = (ranges[k][0] + ranges[k + 1][1]) / 2
        near = [
            g for g in gaps if g[1] <= previous and _distance(cut, g) <= SNAP_EM * em
        ]
        if near:
            g = min(near, key=lambda g: abs(cut - (g[0] + g[1]) / 2))
            edges += [g[1], g[0]]
            previous = g[0]
        else:
            edges += [int(cut), int(cut)]
            previous = int(cut)
    edges.append(left)
    return [(edges[2 * k + 1], edges[2 * k]) for k in range(n)], "widths"


class Texts:
    """MAM's atoms with their maqaf links, and the editions' indexes, read once."""

    def __init__(self):
        self._links = {}
        self._indexes = {}
        self._rows = {}

    def links(self, bkid):
        if bkid not in self._links:
            self._links[bkid] = sptext.book_atom_links(bkid)
        return self._links[bkid]

    def source_rows(self, bkid):
        """(chapter, verse) -> the raw verse row that the sidecar's paths address."""
        if bkid not in self._rows:
            ((_, verses),) = mam_projection.iter_books([bkid])
            self._rows[bkid] = {
                bib_locales.bcvt_get_bcv_triple(bcvt)[1:]: [
                    list(row.CP),
                    list(row.DP),
                    list(row.EP),
                ]
                for bcvt, row in verses.items()
            }
        return self._rows[bkid]

    def index(self, edition):
        if edition not in self._indexes:
            self._indexes[edition] = index_io.read_index(edition)
        return self._indexes[edition]

    def page_spans(self, edition, page):
        """The (bkid, start, stop) spans of atoms that the index puts on a page, in order."""
        index = self.index(edition)
        if edition == editions.SIMANIM_TIQQUN:
            return [
                (occ["bkid"], tuple(leaf["start"]), tuple(leaf["stop"]))
                for occ in index["tiqqun"]["occurrences"]
                for leaf in occ["pages"]
                if leaf["page"] == page
            ]
        spans = [
            (
                rec["bkid"],
                (rec["startc"], rec["startv"], rec["startp"]),
                (rec["stopc"], rec["stopv"], rec["stopp"]),
            )
            for rec in index["recs"]
            if rec["page"] == page
        ]
        # The index does not list a page's records in the order of the text: on Koren's
        # page CH-Hb-565, Habakkuk's record precedes Nahum's, though the page opens with
        # Nahum's last verses. A book that continues from the page before comes first,
        # then the books that begin here, in the canonical order of the books.
        return sorted(
            spans,
            key=lambda s: (s[1] == (1, 1, 1), bib_locales.ALL_BK39_IDS.index(s[0])),
        )

    def type_kinds(self, edition, page):
        """(bkid, chapter, verse, atom) -> the kind of type the index records it in.

        Only the Simanim Tiqqun's index records the type (``tiqqun.type_spans``); an atom
        it does not name is in the page's ordinary type.
        """
        if edition != editions.SIMANIM_TIQQUN:
            return {}
        kinds = {}
        for span in self.index(edition)["tiqqun"].get("type_spans", []):
            if span["page"] != page:
                continue
            for unit in self.page_units(edition, page):
                at = unit["c"], unit["v"], unit["p"]
                if unit["bkid"] == span["bkid"] and tuple(span["start"]) <= at <= tuple(
                    span["stop"]
                ):
                    kinds[unit["bkid"], *at] = span["kind"]
        return kinds

    def page_units(self, edition, page):
        """The page's atoms in the order of the text, each with its maqaf link."""
        units = []
        for bkid, start, stop in self.page_spans(edition, page):
            for (c, v), pairs in self.links(bkid).items():
                for p, (letters, maqaf) in enumerate(pairs, 1):
                    if start <= (c, v, p) <= stop:
                        units.append(
                            {
                                "bkid": bkid,
                                "c": c,
                                "v": v,
                                "p": p,
                                "letters": letters,
                                "maqaf": maqaf,
                            }
                        )
        if not units:
            raise ValueError(f"{edition} {page}: the index puts no atoms on this page")
        return units


def _distance(x, run):
    """How far x is from a run of columns (start, end), end exclusive."""
    a, b = run
    return 0.0 if a <= x < b else min(abs(x - a), abs(x - (b - 1)))


def _split_compound(dark, band, x0, x1, ems, em):
    """Split a maqaf compound's box into its atoms' x-ranges, right to left.

    Each cut is the run of emptiest columns, in the rows of the letters' band below the
    maqaf, nearest the maqaf's predicted place and followed to its ends. The atom on each
    side ends at the run's edge, so neither atom's range holds the maqaf or the space
    beside it. Session 258 cut at the run's middle, and the red bar drifted toward the
    maqaf. At Jeremiah 2:36 the maqaf reaches down to 0.39 of the band in Koren and 0.34
    in the Simanim Tanakh (session 262, 2026-12-16), hence BELOW_MAQAF.
    """
    scale = (x1 - x0) / (sum(ems) + MAQAF_W * (len(ems) - 1))
    lo, hi = band
    low = dark[lo + int(BELOW_MAQAF * (hi - lo + 1)) : hi + 1, x0:x1].sum(axis=0)
    edges, acc = [x1], 0.0
    for k in range(len(ems) - 1):
        acc += ems[k] + MAQAF_W / 2
        x = x1 - acc * scale
        acc += MAQAF_W / 2
        a, b = max(x0, int(x - 0.6 * em)), min(x1, int(x + 0.6 * em))
        seg = low[a - x0 : b - x0]
        if len(seg):
            least = seg.min()
            r0, r1 = min(geometry.runs(seg == least), key=lambda r: _distance(x - a, r))
            # An empty run can reach beyond the place searched, as under a long maqaf.
            r0, r1 = r0 + a - x0, r1 + a - x0
            while least == 0 and r0 > 0 and low[r0 - 1] == 0:
                r0 -= 1
            while least == 0 and r1 < len(low) and low[r1] == 0:
                r1 += 1
            edges += [x0 + r1, x0 + r0]
        else:
            edges += [int(x), int(x)]
    edges.append(x0)
    return [(edges[2 * k + 1], edges[2 * k]) for k in range(len(ems))]


def _align(pieces, units, em, edition):
    """Align the page's pieces of ink with its atoms; return the cost and the path.

    A path step is (first piece, end piece, first atom, end atom, kind), ends exclusive,
    where kind is "word" (pieces matched to atoms), "skip" (a piece left unmatched),
    "skipline" (a whole line left unmatched) or "miss" (an atom left unplaced).
    """
    n_p, n_u = len(pieces), len(units)
    cum = np.concatenate(
        [[0.0], np.cumsum([atom_em(u["letters"], edition) for u in units])]
    )
    not_linked = np.concatenate(
        [[0], np.cumsum([0 if u["maqaf"] else 1 for u in units])]
    )
    widths = np.array([p["x1"] - p["x0"] for p in pieces], dtype=float)
    pcum = np.concatenate([[0.0], np.cumsum(widths)])
    atom_frac, piece_frac = cum / cum[-1], pcum / pcum[-1]
    halfband = max(15, int(0.12 * n_u))
    next_line = [0] * n_p
    for i in range(n_p - 1, -1, -1):
        last = i + 1 >= n_p or pieces[i + 1]["line"] != pieces[i]["line"]
        next_line[i] = i + 1 if last else next_line[i + 1]
    gaps = [p["gap_after"] for p in pieces if p["gap_after"] is not None]
    if not gaps:
        raise ValueError("no gaps between pieces of ink")
    word_gap = float(np.median(gaps))
    inf = float("inf")
    cost = np.full((n_p + 1, n_u + 1), inf)
    back = {}
    cost[0, 0] = 0.0

    def relax(i, j, value, step):
        if value < cost[i, j]:
            cost[i, j] = value
            back[i, j] = step

    for i in range(n_p + 1):
        centre = int(np.searchsorted(atom_frac, piece_frac[i]))
        for j in range(max(0, centre - halfband), min(n_u, centre + halfband) + 1):
            c0 = cost[i, j]
            if c0 == inf:
                continue
            if i < n_p:
                w = widths[i]
                relax(
                    i + 1,
                    j,
                    c0 + (0.6 if w < 0.55 * em else 4.0 + 2.0 * w / em),
                    (i, j, "skip"),
                )
                if pieces[i]["first"]:
                    end = next_line[i]
                    relax(end, j, c0 + 3.0 + 0.5 * (end - i), (i, j, "skipline"))
            if j < n_u:
                relax(i, j + 1, c0 + 8.0, (i, j, "miss"))
            if i >= n_p or j >= n_u:
                continue
            join = 0.0
            for k in range(1, 8):
                ie = i + k - 1
                if ie >= n_p or pieces[ie]["line"] != pieces[i]["line"]:
                    break
                if k > 1:
                    g = pieces[ie - 1]["gap_after"]
                    join += max(0.0, (g - 0.55 * word_gap) / (0.12 * word_gap)) ** 2
                observed = pieces[i]["x1"] - pieces[ie]["x0"]
                after = pieces[ie]["gap_after"]
                bound = 0.0
                if after is not None:
                    bound = max(0.0, (0.45 * word_gap - after) / (0.1 * word_gap)) ** 2
                for m in range(1, 5):
                    if j + m > n_u:
                        break
                    predicted = (cum[j + m] - cum[j] + MAQAF_W * (m - 1)) * em
                    width = math.log(observed / predicted) ** 2 / 0.16**2
                    merge = 3.0 * (not_linked[j + m - 1] - not_linked[j])
                    relax(
                        i + k, j + m, c0 + width + join + bound + merge, (i, j, "word")
                    )
    if cost[n_p, n_u] == inf:
        raise ValueError("alignment failed")
    path, i, j = [], n_p, n_u
    while (i, j) != (0, 0):
        pi, pj, kind = back[i, j]
        path.append((pi, i, pj, j, kind))
        i, j = pi, pj
    path.reverse()
    return float(cost[n_p, n_u]), path


def box_components(gray, box, margin=0):
    """The ink components in a word's box widened by ``margin`` on each side, in the
    page's coordinates.

    A margin keeps a letter whole where the box cuts it, as where a maqaf compound's box
    is split in the rows below the maqaf and a dalet's bar reaches past the cut.
    """
    x0, y0, x1, y1 = box
    y0, x0, x1 = max(0, y0), max(0, int(x0 - margin)), int(x1 + margin)
    crop = gray[y0:y1, x0:x1] < geometry.INK
    return [geometry.shift(c, y0, x0) for c in geometry.components(crop)]


def _letter_height(gray, words, core):
    """The page's letter height in pixels, or None if no ink of letter size is found.

    It is measured in an even sample of the page's located words: the median height of
    the ink components at least 0.35 of the line's core tall and 0.15 of it wide, taken
    again over the heights within 0.75 to 1.15 of that median. Vowels, accents and dots
    are smaller; a letter's ascender or descender is left out by the second median. The
    mark reader compares each letter's height with it (``mark_reader.type_scale``).
    """
    keys = list(words)
    step = max(1, len(keys) // LETTER_SAMPLE)
    heights = [
        c["y1"] - c["y0"]
        for key in keys[::step][:LETTER_SAMPLE]
        for c in box_components(gray, words[key]["box"])
        if c["y1"] - c["y0"] >= 0.35 * core and c["x1"] - c["x0"] >= 0.15 * core
    ]
    if not heights:
        return None
    h0 = float(np.median(heights))
    return float(np.median([h for h in heights if 0.75 * h0 <= h <= 1.15 * h0]))


def load_page(edition, page, rotation_clockwise=0):
    """Return a page's gray levels, upright."""
    image = Image.open(editions.edition_dir(edition) / page).convert("L")
    if rotation_clockwise:
        image = image.rotate(-rotation_clockwise, expand=True)
    return np.asarray(image)


def locate_page(texts, edition, page, rotation_clockwise=0):
    """Locate every atom the index puts on a page.

    Returns (words, page_model): words maps (bkid, chapter, verse, atom) to the atom's box,
    flags and the kind of type the index records it in (``Texts.type_kinds``), or None for
    the page's ordinary type; page_model holds what the mark reader needs (gray levels, em, pitch, and
    the page's letter height, ``_letter_height``), the alignment's cost, its cost per atom as a
    multiple of the edition's typical cost (``cost_ratio``) and the page's flags.
    """
    t_load = time.perf_counter()
    gray = load_page(edition, page, rotation_clockwise)
    t0 = time.perf_counter()
    dark = gray < geometry.INK
    stroke, commonest = geometry.stroke_mask(dark)
    x0, x1 = geometry.text_column(stroke, dark, edition == editions.SIMANIM_TIQQUN)
    rescue = edition in RESCUE_LINES
    lines = geometry.text_lines(
        stroke,
        x0,
        x1,
        commonest,
        rescue=rescue,
        head_rule_row=geometry.head_rule(dark, x0, x1) if rescue else None,
    )
    core = float(np.median([l["hi"] - l["lo"] + 1 for l in lines]))
    pitch = float(np.median(np.diff([l["peak"] for l in lines])))
    pieces = geometry.line_pieces(gray, lines, x0, x1, 0.25 * core)
    units = texts.page_units(edition, page)
    em = sum(p["x1"] - p["x0"] for p in pieces) / sum(
        atom_em(u["letters"], edition) for u in units
    )
    t1 = time.perf_counter()
    for _ in range(2):
        total, path = _align(pieces, units, em, edition)
        ratios = [
            (pieces[pi]["x1"] - pieces[i - 1]["x0"])
            / (
                sum(atom_em(units[t]["letters"], edition) for t in range(pj, j))
                + MAQAF_W * (j - pj - 1)
            )
            for pi, i, pj, j, kind in path
            if kind == "word"
        ]
        em = float(np.median(ratios))
    suspect_lines = set()
    for pi, i, pj, j, kind in path:
        if kind == "skip" and pieces[pi]["x1"] - pieces[pi]["x0"] >= 0.55 * em:
            suspect_lines.add(pieces[pi]["line"])
        elif kind == "skipline":
            suspect_lines.update(pieces[k]["line"] for k in range(pi, i))
        elif kind == "miss":
            suspect_lines.update(
                pieces[k]["line"] for k in (pi - 1, pi) if 0 <= k < len(pieces)
            )
    cost_ratio = total / len(units) / TYPICAL_COST[edition]
    page_flags = (
        [
            f"its page's alignment cost per atom is {cost_ratio:.1f} times its"
            " edition's typical cost"
        ]
        if cost_ratio >= FAR_ABOVE
        else []
    )
    kinds = texts.type_kinds(edition, page)
    words = {}
    for pi, i, pj, j, kind in path:
        if kind != "word":
            continue
        line_no = pieces[pi]["line"]
        line = lines[line_no]
        bx0, bx1 = pieces[i - 1]["x0"], pieces[pi]["x1"]
        ems = [atom_em(units[t]["letters"], edition) for t in range(pj, j)]
        ratio = (bx1 - bx0) / ((sum(ems) + MAQAF_W * (len(ems) - 1)) * em)
        flags = []
        if not 0.8 <= ratio <= 1.25:
            flags.append(f"width {ratio:.2f} of the prediction")
        if line_no in suspect_lines:
            flags.append("its line has unmatched ink or an unplaced atom")
        if any(not units[t]["maqaf"] for t in range(pj, j - 1)):
            flags.append("merged with a neighbour that no maqaf joins")
        flags += page_flags
        for t, (ax0, ax1) in zip(
            range(pj, j),
            _split_compound(dark, (line["lo"], line["hi"]), bx0, bx1, ems, em),
        ):
            u = units[t]
            atom = u["bkid"], u["c"], u["v"], u["p"]
            words[atom] = {
                "atom": list(atom),
                "type": kinds.get(atom),
                "box": [
                    int(ax0),
                    int(line["lo"] - 0.45 * (pitch - core)),
                    int(ax1),
                    int(line["hi"] + BELOW * (pitch - core)),
                ],
                "band": [int(line["lo"]), int(line["hi"])],
                "line": line_no + 1,
                "letters": u["letters"],
                "flags": flags,
            }
    kinds = [step[4] for step in path]
    model = {
        "gray": gray,
        "em": em,
        "pitch": pitch,
        "core": core,
        "letter_height": _letter_height(gray, words, core),
        "column": (int(x0), int(x1)),
        "lines": len(lines),
        "pieces": len(pieces),
        "atoms": len(units),
        "unplaced": kinds.count("miss"),
        "skipped": kinds.count("skip") + kinds.count("skipline"),
        "cost": round(total, 1),
        "cost_ratio": round(cost_ratio, 2),
        "flags": page_flags,
        # Opening the scan; the first open of an online-only OneDrive file downloads it.
        "seconds_load": round(t0 - t_load, 2),
        "seconds_geometry": round(t1 - t0, 2),
        "seconds_alignment": round(time.perf_counter() - t1, 2),
    }
    return words, model
