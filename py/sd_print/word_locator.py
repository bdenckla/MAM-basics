"""Find a word's box on a scanned page of Koren, the Simanim Tanakh or the Simanim Tiqqun.

The scan-pages index (``in/scan-pages/<edition>.json``) says which atoms a page holds. This
module finds the page's runs of ink (``geometry``) and aligns them with those atoms by
dynamic programming, using each atom's predicted width from its letters. A maqaf compound
is set as one run of ink, so its box is split between its atoms at the emptiest column
near the predicted cut.

No OCR is used: none is installed on the machine where these tools were built.

Each located word carries flags for the confirming agent: the box's width differs from the
prediction by more than a quarter, the word's line had a wide piece of ink left unmatched
or an atom of MAM's left unplaced, or the word was merged with its neighbour although no
maqaf joins them. In the first print pilot, the one misplaced word (Ezekiel 36:32 in the
Simanim Tiqqun, where the Tiqqun prints a word that MAM's atoms lack) was on such a line.
"""

import math
import time

import numpy as np
from PIL import Image

from mb_cmn import bib_locales
from scan_pages import editions
from scan_pages import index_io
from scan_pages import text as sptext
from sd_print import geometry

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


def atom_em(letters):
    """An atom's predicted width in ems."""
    return sum(REL_W[ch] for ch in letters) + LETTER_GAP * (len(letters) - 1)


def letter_range(letters, number, x0, x1):
    """The x-range of the word's letter ``number`` (from 1, right to left) in its box."""
    ems = [REL_W[ch] for ch in letters]
    scale = (x1 - x0) / (sum(ems) + LETTER_GAP * (len(ems) - 1))
    right = x1 - (sum(ems[: number - 1]) + LETTER_GAP * (number - 1)) * scale
    return right - ems[number - 1] * scale, right


class Texts:
    """MAM's atoms with their maqaf links, and the editions' indexes, read once."""

    def __init__(self):
        self._links = {}
        self._indexes = {}

    def links(self, bkid):
        if bkid not in self._links:
            self._links[bkid] = sptext.book_atom_links(bkid)
        return self._links[bkid]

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


def _split_compound(dark, band, x0, x1, ems, em):
    """Split a maqaf compound's box into its atoms' x-ranges, right to left."""
    scale = (x1 - x0) / (sum(ems) + MAQAF_W * (len(ems) - 1))
    lo, hi = band
    low = dark[lo + int(0.3 * (hi - lo + 1)) : hi + 1, x0:x1].sum(axis=0)
    cuts, acc = [], 0.0
    for k in range(len(ems) - 1):
        acc += ems[k] + MAQAF_W / 2
        x = x1 - acc * scale
        acc += MAQAF_W / 2
        a, b = max(x0, int(x - 0.6 * em)), min(x1, int(x + 0.6 * em))
        seg = low[a - x0 : b - x0]
        if len(seg):
            emptiest = np.nonzero(seg == seg.min())[0]
            x = a + int(emptiest[len(emptiest) // 2])
        cuts.append(int(x))
    edges = [x1] + cuts + [x0]
    return [(edges[k + 1], edges[k]) for k in range(len(ems))]


def _align(pieces, units, em):
    """Align the page's pieces of ink with its atoms; return the cost and the path.

    A path step is (first piece, end piece, first atom, end atom, kind), ends exclusive,
    where kind is "word" (pieces matched to atoms), "skip" (a piece left unmatched),
    "skipline" (a whole line left unmatched) or "miss" (an atom left unplaced).
    """
    n_p, n_u = len(pieces), len(units)
    cum = np.concatenate([[0.0], np.cumsum([atom_em(u["letters"]) for u in units])])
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


def load_page(edition, page, rotation_clockwise=0):
    """Return a page's gray levels, upright."""
    image = Image.open(editions.edition_dir(edition) / page).convert("L")
    if rotation_clockwise:
        image = image.rotate(-rotation_clockwise, expand=True)
    return np.asarray(image)


def locate_page(texts, edition, page, rotation_clockwise=0):
    """Locate every atom the index puts on a page.

    Returns (words, page_model): words maps (bkid, chapter, verse, atom) to the atom's box
    and flags; page_model holds what the mark reader needs (gray levels, em, pitch).
    """
    t_load = time.perf_counter()
    gray = load_page(edition, page, rotation_clockwise)
    t0 = time.perf_counter()
    dark = gray < geometry.INK
    stroke, commonest = geometry.stroke_mask(dark)
    x0, x1 = geometry.text_column(stroke, dark, edition == editions.SIMANIM_TIQQUN)
    lines = geometry.text_lines(stroke, x0, x1, commonest)
    core = float(np.median([l["hi"] - l["lo"] + 1 for l in lines]))
    pitch = float(np.median(np.diff([l["peak"] for l in lines])))
    pieces = geometry.line_pieces(gray, lines, x0, x1, 0.25 * core)
    units = texts.page_units(edition, page)
    em = sum(p["x1"] - p["x0"] for p in pieces) / sum(
        atom_em(u["letters"]) for u in units
    )
    t1 = time.perf_counter()
    for _ in range(2):
        total, path = _align(pieces, units, em)
        ratios = [
            (pieces[pi]["x1"] - pieces[i - 1]["x0"])
            / (
                sum(atom_em(units[t]["letters"]) for t in range(pj, j))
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
    words = {}
    for pi, i, pj, j, kind in path:
        if kind != "word":
            continue
        line_no = pieces[pi]["line"]
        line = lines[line_no]
        bx0, bx1 = pieces[i - 1]["x0"], pieces[pi]["x1"]
        ems = [atom_em(units[t]["letters"]) for t in range(pj, j)]
        ratio = (bx1 - bx0) / ((sum(ems) + MAQAF_W * (len(ems) - 1)) * em)
        flags = []
        if not 0.8 <= ratio <= 1.25:
            flags.append(f"width {ratio:.2f} of the prediction")
        if line_no in suspect_lines:
            flags.append("its line has unmatched ink or an unplaced atom")
        if any(not units[t]["maqaf"] for t in range(pj, j - 1)):
            flags.append("merged with a neighbour that no maqaf joins")
        for t, (ax0, ax1) in zip(
            range(pj, j),
            _split_compound(dark, (line["lo"], line["hi"]), bx0, bx1, ems, em),
        ):
            u = units[t]
            words[u["bkid"], u["c"], u["v"], u["p"]] = {
                "box": [
                    int(ax0),
                    int(line["lo"] - 0.45 * (pitch - core)),
                    int(ax1),
                    int(line["hi"] + 0.55 * (pitch - core)),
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
        "column": (int(x0), int(x1)),
        "lines": len(lines),
        "pieces": len(pieces),
        "atoms": len(units),
        "unplaced": kinds.count("miss"),
        "skipped": kinds.count("skip") + kinds.count("skipline"),
        "cost": round(total, 1),
        # Opening the scan; the first open of an online-only OneDrive file downloads it.
        "seconds_load": round(t0 - t_load, 2),
        "seconds_geometry": round(t1 - t0, 2),
        "seconds_alignment": round(time.perf_counter() - t1, 2),
    }
    return words, model
