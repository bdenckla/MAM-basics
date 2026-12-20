"""OCR beside the word locator: the word index's second pass (Ben's 296-8 A of 2026-12-18).

doc/scan-pages.md, "Word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun",
5.7, is the design. After the word locator has placed a page's slots, Tesseract reads the
page's text column one line at a time, and the letters it reads are aligned with MAM's letters
of the page's slots. Each slot that OCR places gets OCR's own box, from the ink of its aligned
letters. That box counts where at least two of the slot's letters, and at least half of them,
are aligned with the same letter (``strong``), and the slot is not one OCR leaves alone
(``checked``) (``counted``). ``words_settle`` weighs it against the locator's box, and reads
OCR's letters inside each candidate box (``letters_in``, ``letter_score``) to choose between
them (Ben's 313-5 A of 2026-12-20, 5.8).

The method is session 296g's trial of 2026-12-18 on the 38 pages of the 71 sites' open sites,
unchanged: the scan turned black and white at gray level ``INK``, which drops the ink showing
through from the other side of the leaf; line bands from the column's ink profile; each band
read in single-line mode, and again as a raw line where that mode reads nothing; the letters
aligned by edit distance with a free prefix and suffix, so that a heading or the notes at the
page's foot cost nothing. Letters only: final forms are folded to their ordinary forms, and
every point, accent and other mark that Tesseract gives is dropped.

The model is tessdata_best's ``heb.traineddata``, in ``in/tessdata/``, checked by its SHA-256.
"""

import hashlib
import statistics

import numpy as np
import tesserocr
from PIL import Image

from mb_cmn import paths
from scan_pages import editions

# The model: tessdata_best's heb.traineddata, Git blob 0fc27335b628e0e7992c58804c0437662ec54b06
# in github.com/tesseract-ocr/tessdata_best, unchanged there since its first commit of
# 2017-09-14 (Apache-2.0).
MODEL_FILE = "heb.traineddata"
MODEL_SHA256 = "dbaa827aea6bc21215638447f17783a1004987c2d0bf5573d111fee397abdae5"
# Darker than this gray level is ink; lighter, the paper and the show-through.
INK = 140
# How far beyond the locator's text column OCR reads, in pixels, on each side.
MARGIN = 60
# The band read for each line: this fraction of the line pitch above and below its peak.
HALF = 0.4
# Each band is shrunk by this factor before Tesseract reads it.
SCALE = 0.7
# Rough ems in scan pixels, for the line bands' pitch search and the grouping of an atom's
# letters: Koren's from session 301, the Simanim Tanakh's from session 296f's decisions
# page, the Simanim Tiqqun's from its line pitch.
EM = {editions.KOREN: 60, editions.SIMANIM_TANAKH: 50, editions.SIMANIM_TIQQUN: 45}
# Letters that Tesseract confuses, which the alignment substitutes at half cost.
SIMILAR = {
    frozenset(pair)
    for pair in (
        "לכ",
        "דר",
        "הח",
        "הת",
        "וי",
        "וז",
        "בכ",
        "גנ",
        "טמ",
        "עצ",
        "נכ",
        "שע",
        "חת",
        "סמ",
        "בפ",
        "צע",
    )
}
_FOLD = str.maketrans("ךםןףץ", "כמנפצ")


def model_dir():
    """The folder that holds the OCR model."""
    return paths.repo_root() / "in" / "tessdata"


def is_letter(ch):
    """Whether ``ch`` is a Hebrew letter."""
    return "\N{HEBREW LETTER ALEF}" <= ch <= "\N{HEBREW LETTER TAV}"


class Reader:
    """Tesseract with the Hebrew model, reading one line band at a time."""

    def __init__(self):
        model = model_dir() / MODEL_FILE
        digest = hashlib.sha256(model.read_bytes()).hexdigest()
        if digest != MODEL_SHA256:
            raise ValueError(f"{model}: SHA-256 {digest}, not {MODEL_SHA256}")
        self._api = tesserocr.PyTessBaseAPI(
            path=str(model_dir()), lang="heb", psm=tesserocr.PSM.SINGLE_LINE
        )
        self._api.SetVariable("user_defined_dpi", "300")

    def provenance(self):
        """What the header's generated_by records of the OCR."""
        return {
            "engine": f"Tesseract {self._api.Version()}",
            "binding": f"tesserocr {tesserocr.__version__}",
            "model": f"tessdata_best {MODEL_FILE}",
            "model_sha256": MODEL_SHA256,
        }

    def close(self):
        self._api.End()

    def _recognize(self, band):
        api = self._api
        api.SetImage(band)
        api.Recognize()
        if len((api.GetUTF8Text() or "").strip()) < 2:
            # A band that single-line mode reads as empty is read again as a raw line.
            api.SetPageSegMode(tesserocr.PSM.RAW_LINE)
            api.SetImage(band)
            api.Recognize()
            api.SetPageSegMode(tesserocr.PSM.SINGLE_LINE)

    def read_page(self, gray, column, edition):
        """Read a page's text column, line by line.

        ``gray`` is the page's gray levels, upright (``word_locator.load_page``), and
        ``column`` the locator's text column. Returns ``{"symbols", "lines"}``: each symbol
        with its line, word, text and box in the page's pixels, and each line's band.
        """
        height, width = gray.shape
        x0, x1 = max(0, column[0] - MARGIN), min(width, column[1] + MARGIN)
        col = Image.fromarray(np.where(gray[:, x0:x1] < INK, 0, 255).astype(np.uint8))
        peaks, pitch = _bands(col, EM[edition])
        half = round(HALF * pitch)
        symbols, lines, word = [], [], -1
        for li, peak in enumerate(peaks):
            y0, y1 = max(0, peak - half), min(col.height, peak + half)
            band = col.crop((0, y0, col.width, y1))
            band = band.resize(
                (round(band.width * SCALE), round(band.height * SCALE)), Image.LANCZOS
            )
            self._recognize(band)
            lines.append({"line": li, "box": [x0, y0, x1, y1], "peak": peak})
            iterator = self._api.GetIterator()
            for it in tesserocr.iterate_level(iterator, tesserocr.RIL.SYMBOL):
                if it.Empty(tesserocr.RIL.SYMBOL):
                    continue
                if it.IsAtBeginningOf(tesserocr.RIL.WORD):
                    word += 1
                box = it.BoundingBox(tesserocr.RIL.SYMBOL)
                if box is None:
                    continue
                bx0, by0, bx1, by1 = box
                symbols.append(
                    {
                        "line": li,
                        "word": word,
                        "text": it.GetUTF8Text(tesserocr.RIL.SYMBOL),
                        "box": [
                            round(x0 + bx0 / SCALE),
                            round(y0 + by0 / SCALE),
                            round(x0 + bx1 / SCALE),
                            round(y0 + by1 / SCALE),
                        ],
                    }
                )
        return {"symbols": symbols, "lines": lines}


def _bands(col, em):
    """Line bands from the column's horizontal ink profile: each line's letters are a peak.

    The pitch is the profile's strongest autocorrelation between 1.5 and 5 ems; a peak must be
    at least 0.05 of the highest, so that a short line, such as one holding only two words, is
    kept, and of peaks closer than 0.6 of the pitch only the higher is kept.
    """
    dark = (np.asarray(col) < INK).astype(float)
    profile = dark.sum(axis=1)
    k = max(3, int(0.35 * em))
    smooth = np.convolve(profile, np.ones(k) / k, mode="same")
    centred = smooth - smooth.mean()
    lags = range(int(1.5 * em), int(5 * em))
    correlation = [float((centred[:-lag] * centred[lag:]).sum()) for lag in lags]
    pitch = list(lags)[int(np.argmax(correlation))]
    floor = 0.05 * smooth.max()
    peaks = [
        y
        for y in range(1, len(smooth) - 1)
        if smooth[y] >= floor
        and smooth[y] >= smooth[y - 1]
        and smooth[y] > smooth[y + 1]
    ]
    peaks.sort(key=lambda y: -smooth[y])
    kept = []
    for y in peaks:
        if all(abs(y - q) >= 0.6 * pitch for q in kept):
            kept.append(y)
    return sorted(kept), pitch


def _sub_cost(a, b):
    if a == b:
        return 0.0
    return 0.5 if frozenset((a, b)) in SIMILAR else 1.0


def _semiglobal(m, o):
    """Align every MAM letter ``m[i]`` with the OCR letters ``o``, which may have extra text
    before and after: edit distance with a free OCR prefix and suffix. Returns, for each MAM
    letter, the index of its OCR letter (a match or a substitution) or None."""
    n, k = len(m), len(o)
    out = [None] * n
    if not n or not k:
        return out
    gap = 1.0
    cost = np.array([[_sub_cost(a, b) for b in o] for a in m], dtype=np.float32)
    table = np.zeros((n + 1, k + 1), dtype=np.float32)
    table[:, 0] = np.arange(n + 1) * gap
    idx = np.arange(k + 1, dtype=np.float32)
    for i in range(1, n + 1):
        row = np.empty(k + 1, dtype=np.float32)
        row[0] = table[i - 1, 0] + gap
        row[1:] = np.minimum(table[i - 1, :-1] + cost[i - 1], table[i - 1, 1:] + gap)
        table[i] = np.minimum.accumulate(row - gap * idx) + gap * idx
    j = int(np.argmin(table[n]))
    i = n
    while i > 0 and j > 0:
        if abs(table[i, j] - (table[i - 1, j - 1] + cost[i - 1, j - 1])) < 1e-4:
            out[i - 1] = j - 1
            i, j = i - 1, j - 1
        elif abs(table[i, j] - (table[i - 1, j] + gap)) < 1e-4:
            i -= 1
        else:
            j -= 1
    return out


def align(ocr, slots, edition):
    """OCR's box for each of a page's slots, in the slots' order, or None where OCR placed
    none of its letters.

    Each box is ``{"box", "line", "letters", "matched", "exact"}``: the box spans the ink of
    the slot's aligned letters on the line that holds most of them, in their largest group
    with no gap wider than 1.5 ems, widened at either end by the matched letters' mean width
    for each letter unmatched there, and runs the height of that line's band. ``letters`` is the
    slot's count of letters, ``matched`` the count of them in the box's group, and ``exact``
    the count aligned with the same letter.
    """
    # A word of one letter is noise, a rule or an ornament, or a stretched letter read many
    # times: no atom of MAM's text is a single letter.
    letters_in_word = {}
    for sym in ocr["symbols"]:
        if any(is_letter(ch) for ch in sym["text"]):
            letters_in_word[sym["word"]] = letters_in_word.get(sym["word"], 0) + 1
    o_chars, o_sym = [], []
    for k, sym in enumerate(ocr["symbols"]):
        if letters_in_word.get(sym["word"], 0) < 2:
            continue
        for ch in sym["text"]:
            if is_letter(ch):
                o_chars.append(ch.translate(_FOLD))
                o_sym.append(k)
    m_chars, m_slot, m_pos = [], [], []
    for s, slot in enumerate(slots):
        for p, ch in enumerate(ch for ch in slot["letters"] if is_letter(ch)):
            m_chars.append(ch.translate(_FOLD))
            m_slot.append(s)
            m_pos.append(p)
    mapped = _semiglobal(m_chars, o_chars)
    pairs = {}
    for mi, s in enumerate(m_slot):
        pairs.setdefault(s, []).append((m_pos[mi], mapped[mi], mi))
    em = EM[edition]
    bands = {line["line"]: line["box"] for line in ocr["lines"]}
    out = []
    for s in range(len(slots)):
        mine = pairs.get(s, [])
        syms = [(p, ocr["symbols"][o_sym[oi]]) for p, oi, _ in mine if oi is not None]
        if not syms:
            out.append(None)
            continue
        exact = sum(
            1 for _, oi, mi in mine if oi is not None and o_chars[oi] == m_chars[mi]
        )
        line = statistics.mode(sym["line"] for _, sym in syms)
        on = sorted(
            ((p, sym) for p, sym in syms if sym["line"] == line),
            key=lambda ps: ps[1]["box"][0],
        )
        # An atom's letters stand together: split them where a gap between neighbours
        # exceeds 1.5 ems, and keep the group with the most.
        groups = [[on[0]]]
        for a, b in zip(on, on[1:]):
            if b[1]["box"][0] - a[1]["box"][2] > 1.5 * em:
                groups.append([])
            groups[-1].append(b)
        on = max(groups, key=len)
        x0 = min(sym["box"][0] for _, sym in on)
        x1 = max(sym["box"][2] for _, sym in on)
        width = (x1 - x0) / len(on)
        first, last = min(p for p, _ in on), max(p for p, _ in on)
        # Hebrew runs right to left: a word's earlier letters lie to the right.
        x1 += round(first * width)
        x0 -= round((len(mine) - 1 - last) * width)
        band = bands[line]
        out.append(
            {
                "box": [x0, band[1], x1, band[3]],
                "line": line,
                "letters": len(mine),
                "matched": len(on),
                "exact": exact,
            }
        )
    return out


def centre_inside(box, other):
    """Whether the centre of ``box`` lies inside ``other``."""
    x, y = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    return other[0] <= x <= other[2] and other[1] <= y <= other[3]


def letters_of(text):
    """The Hebrew letters of ``text``, final forms folded, every mark dropped."""
    return "".join(ch.translate(_FOLD) for ch in text if is_letter(ch))


def letters_in(ocr, box):
    """The letters OCR read (``Reader.read_page``) whose centres lie inside ``box``, right
    to left, as ``letters_of`` gives them."""
    inside = [
        sym
        for sym in ocr["symbols"]
        if box[0] <= (sym["box"][0] + sym["box"][2]) / 2 <= box[2]
        and box[1] <= (sym["box"][1] + sym["box"][3]) / 2 <= box[3]
    ]
    inside.sort(key=lambda sym: -(sym["box"][0] + sym["box"][2]) / 2)
    return "".join(letters_of(sym["text"]) for sym in inside)


def letter_score(want, read):
    """How well the letters ``read`` in a box match a word's letters ``want``, both from
    ``letters_of``: 1 less their edit distance, with ``SIMILAR`` letters at half cost, over the
    longer length, rounded to three places; 0 where either is empty."""
    if not want or not read:
        return 0.0
    prev = list(range(len(read) + 1))
    for i, a in enumerate(want, 1):
        cur = [i]
        for j, b in enumerate(read, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + _sub_cost(a, b)))
        prev = cur
    return round(1 - prev[-1] / max(len(want), len(read)), 3)


def strong(mine):
    """Whether OCR's box for a slot (``align``) counts: at least two of the slot's letters,
    and at least half of them, are aligned with the same letter.

    Session 295e's measurements of 2026-12-18, on boxes the locator did not doubt where OCR's
    box disagreed (doc/scan-pages.md, section 11): where fewer than half the atom's letters
    matched exactly, OCR's box was on the atom at 1 of 20 places looked at, mostly a word of
    the Simanim Tiqqun's notes or headings, and the locator's at 17; where only one letter of
    a two-letter atom matched, OCR's box was on the atom at 3 of 15, and the locator's at 11.
    """
    return mine["exact"] >= 2 and 2 * mine["exact"] >= mine["letters"]


def checked(edition, kq):
    """Whether OCR checks a slot of an edition's page, given whether the slot is drawn from
    a ketiv/qere.

    At a ketiv/qere the Simanim Tanakh's text has the pointed qere and, beside it, the
    ketiv's letters unpointed in grey type (doc/scan-pages.md, 5.6). OCR, which reads
    letters only, cannot tell the two apart, so it does not check such a slot there:
    session 295e's random sample of 2026-12-18 found OCR's box on the grey ketiv, and the
    locator's on the qere, at all 5 such slots where the two disagreed (section 11).
    """
    return not (edition == editions.SIMANIM_TANAKH and kq)


def counted(placed, slots, edition, size):
    """OCR's box for each of a page's slots (``align``), in the slots' order, where it is
    ``strong`` and the slot ``checked``, clipped to the image of ``size`` [width, height];
    None elsewhere, and where clipping leaves no box."""
    width, height = size
    out = []
    for mine, slot in zip(placed, slots):
        box = None
        if mine is not None and strong(mine) and checked(edition, slot["kq"]):
            x0, y0, x1, y1 = mine["box"]
            x0, y0, x1, y1 = max(0, x0), max(0, y0), min(width, x1), min(height, y1)
            if x0 < x1 and y0 < y1:
                box = [x0, y0, x1, y1]
        out.append(box)
    return out
