"""Read the form of a shewa or a dot at a located letter of an edition's scan.

In the Simanim Tanakh and the Simanim Tiqqun a vocal shewa's two squares are larger than a
resting shewa's, and a dagesh ḥazaq is larger than a dagesh qal. Koren has a vocal shewa
larger than a resting one, but one size of dagesh. The reader measures the area of each
mark (its ink pixels, gray level below 128, 8-connected) and compares it with the
edition's two sizes.

Its answers are "vocal" or "resting" for a shewa, "hazaq" or "qal" for a dot, and three
flags: "undistinguished" (a dot in Koren, or in a word that the Simanim Tiqqun sets in the
qere font, below, each of which has one size of dagesh), "other" (a mark that is neither,
such as a ḥataf with a bar to the left of the two dots) and "unreadable" (no mark of the
expected shape where the letter is, an area between the edition's sizes, a mark whose
size and shape, or whose size before and after scaling, disagree, or a shewa in a word
set in the qere font).

The shewa's thresholds come from the areas measured on the first pilot's 63 marks in
session 258, 2026-12-15, by this module's own way of measuring; the Simanim editions'
dot thresholds come from session 271's census of 2026-12-16 (``DOT_AREAS``).

In the Simanim editions the larger forms are squares and the smaller ones diamonds. The
type varies within a page, and its dots mostly follow it. At the end of Deuteronomy 22:12 in
the Simanim Tiqqun the words are set in smaller type, whose letters stand about 0.85 of
the page's letter height, and the bet's dagesh ḥazaq there measures 71 square pixels,
where the page's other squares measure 107 at the median. The five lines before the
Song at the Sea and the five after it (the Simanim Tiqqun's C078.jpg) keep the full
height but are narrower, about 0.80 and 0.76 of the ordinary width, and so are their
dots. So a dot's area is divided by the type's scale at its word (``type_scale``) before
it is compared with the edition's sizes. The height scale compares each letter's height
with that letter's own usual height (``LETTER_HEIGHTS``), at the page's letter height
(``word_locator._letter_height``); the width scale does the same for widths
(``LETTER_WIDTHS``). Both are measured against the page's own letters, since the limits
were measured on unscaled areas across pages whose type differs: in session 271's
census, the Simanim Tiqqun's letters stand about 52 pixels high on its pages up to
C228.jpg and about 58 on those from C282.jpg on, as on C261.jpg, and the later pages'
dots are larger by about a fifth.

The type's scale may settle a dot whose area is between the edition's sizes, but it may
not carry a dot from one size to the other: such a dot is flagged unreadable. At 2 Kings
4:23 in the Simanim Tiqqun (C261.jpg, the first pilot's S21), the qere is set in the
qere font, whose letters are about 0.7 of the ordinary width, but the dagesh qal in its
first atom's tav, 45 square pixels, is no smaller than the ordinary font's, and scaled it
would measure the ḥazaq size.

The Simanim Tiqqun sets some words, such as that qere, in the qere font, a lighter font
with its own marks. Its index records the words found in it
(``word_locator.Texts.type_kinds``). There the reader answers a dot it finds
"undistinguished", as in Koren, and flags a shewa unreadable (``QERE_FONT_SHEWA``).

A dot is taken only if its centre lies above the foot of its letter's ink
(``letter_foot``). In the Simanim Tanakh a line's band reaches below its letters, and on
session 271's census pages the reader had taken 38 marks under their letters, a vowel or
the upper square of a vocal shewa, for the letter's dagesh; 25 of its answers there were
wrong.

In the Simanim Tiqqun a dot's shape must also agree with its size: a dagesh ḥazaq is a
square and a dagesh qal a diamond (``SHAPE_EDITIONS``), and a dot whose size and shape
disagree is flagged unreadable. In the Simanim Tanakh, where the census found the two
sizes well apart, size alone decides.

A shewa's marks are compared by size alone, unscaled; whether the shewa's sizes need the
type's scale has not been measured. In the Simanim editions a pair of the smaller size
that fills ``SQUARE_FILL`` of its box, as the larger forms do, is flagged unreadable.
"""

import numpy as np

from scan_pages import tiqqun
from sd_editions import geometry
from sd_editions import word_locator

# (largest resting area, smallest vocal area), in pixels at the scan's resolution.
SHEWA_AREAS = {
    "koren": (105, 130),
    "simanim-tanakh": (70, 82),
    "simanim-tiqqun": (70, 82),
}
# (largest qal area, smallest hazaq area), compared with a dot's area scaled by the type
# (``read_dot``). Koren has one size of dagesh. Session 271's census, 2026-12-16, of the
# dots in begedkefet letters with a dagesh in MAM's text: on 19 pages of the Simanim
# Tiqqun, 388 squares measured 65 to 166 and 1,172 of 1,180 diamonds 50 or less; on 16
# pages of the Simanim Tanakh, 213 of 215 squares measured 90 or more and 739 of 744
# diamonds 80 or less.
DOT_AREAS = {
    "simanim-tanakh": (80, 90),
    "simanim-tiqqun": (50, 60),
}
# The editions where a dot's shape must agree with its size: a dagesh hazaq is a square,
# filling at least DOT_SQUARE_FILL of its box, and a dagesh qal a diamond, filling at most
# DOT_DIAMOND_FILL of it, as in session 271's census.
SHAPE_EDITIONS = ("simanim-tiqqun",)
DOT_SQUARE_FILL = 0.88
DOT_DIAMOND_FILL = 0.80
# The editions whose larger shewa is a pair of squares, and the share of its box that a
# shewa's mark of the smaller size must fill to be taken for a square, as a larger form
# in smaller type.
SQUARE_FORMS = ("simanim-tanakh", "simanim-tiqqun")
SQUARE_FILL = 0.93
# The answer for a dot found where the type has one size of dagesh.
UNDISTINGUISHED = "undistinguished"
# A word that the Simanim Tiqqun's index records in the qere font (``tiqqun.QERE_FONT``,
# ``word_locator.Texts.type_kinds``) has that font's marks. Its dagesh is a small round
# dot whether hazaq or qal: on C079.jpg its three dagesh hazaq, in the qere at Exodus 16:2
# and 16:7, measure 32, 32 and 40 square pixels, where the ordinary font's measure 69 to
# 129 and its dagesh qal 29 to 44; on C261.jpg its two dagesh qal, in the tav of the qere
# at 2 Kings 4:16 and 4:23, measure 44 and 45 (session 274, 2026-12-16). So the reader
# answers a dot found there UNDISTINGUISHED, as in Koren, by Ben's decision 4B of
# 2026-12-16: "4B, i.e. I concur with your recommendation to use "undistinguished"". That
# replaced a dagesh qal hardcoded at those two tavs from the sidecar's entries: a dot
# site is a place where the sidecar departs from SDS's rules (``sample``), as both tavs
# are, so an answer taken from MAM's data could only agree with the sidecar there. Nobody
# has measured the qere font's shewas, so a shewa there is flagged unreadable.
QERE_FONT_DOT = ", in the qere font, which has one size of dagesh"
QERE_FONT_SHEWA = ", in the qere font, whose shewas are not measured"
# A factor of the type's scale outside this range is taken as not measured.
TYPE_RANGE = (0.6, 1.2)
# A factor within this range is taken as 1, so that the noise of measuring ordinary type
# does not move a dot's area across a limit: on session 271's census pages, it moved 12
# diamonds of 48 to 50 square pixels, 11 of them on the Simanim Tiqqun's C309.jpg, past
# its qal limit of 50. The measure names the factors used.
TYPE_NEAR = (0.95, 1.05)
# A letter's ink is measured from the component of which at least this share lies in its
# range, so that two letters whose ink touches are not measured as one.
WITHIN = 0.7
# Each letter's usual height and width in ordinary type, over the page's letter height
# (``word_locator._letter_height``): the median of its ink (``letter_ink``), measured by
# session 274 on 2026-12-16 on session 271's census pages, 19 of the Simanim Tiqqun and
# 16 of the Simanim Tanakh, leaving out the Simanim Tiqqun's lines in narrower or smaller
# type (C078.jpg lines 2-6 and 37-41, C228.jpg lines 41 and 42). Each letter has at least
# 30 measurements, from 50 (tet in the Simanim Tanakh) to 2,105 (vav in the Simanim
# Tiqqun), and their middle half spans at most 0.06. Yod, lamed, qof and the final forms
# are left out, since their height is not the body's, and so are a letter's widths that
# spread more widely (dalet, tet and shin in the Simanim Tiqqun).
LETTER_HEIGHTS = {
    "simanim-tanakh": {
        "\N{HEBREW LETTER ALEF}": 0.98,
        "\N{HEBREW LETTER BET}": 1.0,
        "\N{HEBREW LETTER GIMEL}": 1.0,
        "\N{HEBREW LETTER DALET}": 1.0,
        "\N{HEBREW LETTER HE}": 1.0,
        "\N{HEBREW LETTER VAV}": 1.0,
        "\N{HEBREW LETTER ZAYIN}": 1.0,
        "\N{HEBREW LETTER HET}": 1.02,
        "\N{HEBREW LETTER TET}": 1.0,
        "\N{HEBREW LETTER KAF}": 1.0,
        "\N{HEBREW LETTER MEM}": 1.0,
        "\N{HEBREW LETTER NUN}": 1.0,
        "\N{HEBREW LETTER SAMEKH}": 1.0,
        "\N{HEBREW LETTER AYIN}": 1.11,
        "\N{HEBREW LETTER PE}": 1.0,
        "\N{HEBREW LETTER TSADI}": 1.0,
        "\N{HEBREW LETTER RESH}": 1.0,
        "\N{HEBREW LETTER SHIN}": 1.02,
        "\N{HEBREW LETTER TAV}": 1.0,
    },
    "simanim-tiqqun": {
        "\N{HEBREW LETTER ALEF}": 1.21,
        "\N{HEBREW LETTER BET}": 1.07,
        "\N{HEBREW LETTER GIMEL}": 1.03,
        "\N{HEBREW LETTER DALET}": 1.09,
        "\N{HEBREW LETTER HE}": 1.09,
        "\N{HEBREW LETTER VAV}": 1.0,
        "\N{HEBREW LETTER ZAYIN}": 1.0,
        "\N{HEBREW LETTER HET}": 1.09,
        "\N{HEBREW LETTER TET}": 1.02,
        "\N{HEBREW LETTER KAF}": 0.98,
        "\N{HEBREW LETTER MEM}": 1.02,
        "\N{HEBREW LETTER NUN}": 0.98,
        "\N{HEBREW LETTER SAMEKH}": 1.0,
        "\N{HEBREW LETTER AYIN}": 1.19,
        "\N{HEBREW LETTER PE}": 1.23,
        "\N{HEBREW LETTER TSADI}": 1.06,
        "\N{HEBREW LETTER RESH}": 1.0,
        "\N{HEBREW LETTER SHIN}": 1.15,
        "\N{HEBREW LETTER TAV}": 1.0,
    },
}
LETTER_WIDTHS = {
    "simanim-tanakh": {
        "\N{HEBREW LETTER ALEF}": 0.8,
        "\N{HEBREW LETTER BET}": 0.76,
        "\N{HEBREW LETTER GIMEL}": 0.52,
        "\N{HEBREW LETTER DALET}": 0.77,
        "\N{HEBREW LETTER HE}": 0.76,
        "\N{HEBREW LETTER VAV}": 0.33,
        "\N{HEBREW LETTER ZAYIN}": 0.41,
        "\N{HEBREW LETTER HET}": 0.79,
        "\N{HEBREW LETTER TET}": 0.88,
        "\N{HEBREW LETTER KAF}": 0.73,
        "\N{HEBREW LETTER MEM}": 0.86,
        "\N{HEBREW LETTER NUN}": 0.45,
        "\N{HEBREW LETTER SAMEKH}": 0.86,
        "\N{HEBREW LETTER AYIN}": 0.83,
        "\N{HEBREW LETTER PE}": 0.68,
        "\N{HEBREW LETTER TSADI}": 0.73,
        "\N{HEBREW LETTER RESH}": 0.73,
        "\N{HEBREW LETTER SHIN}": 1.04,
        "\N{HEBREW LETTER TAV}": 0.85,
    },
    "simanim-tiqqun": {
        "\N{HEBREW LETTER ALEF}": 1.02,
        "\N{HEBREW LETTER BET}": 0.98,
        "\N{HEBREW LETTER GIMEL}": 0.57,
        "\N{HEBREW LETTER HE}": 1.0,
        "\N{HEBREW LETTER VAV}": 0.38,
        "\N{HEBREW LETTER ZAYIN}": 0.38,
        "\N{HEBREW LETTER HET}": 0.92,
        "\N{HEBREW LETTER KAF}": 0.98,
        "\N{HEBREW LETTER MEM}": 1.04,
        "\N{HEBREW LETTER NUN}": 0.46,
        "\N{HEBREW LETTER SAMEKH}": 0.94,
        "\N{HEBREW LETTER AYIN}": 0.87,
        "\N{HEBREW LETTER PE}": 0.84,
        "\N{HEBREW LETTER TSADI}": 0.87,
        "\N{HEBREW LETTER RESH}": 0.94,
        "\N{HEBREW LETTER TAV}": 0.98,
    },
}
SHEWA, DOT = "shewa", "dot"
# The letters whose dot the reader measures: a dagesh qal stands only in these, so only in
# these can a dot's size say qal or ḥazaq (``sample._is_dot_site``, Ben's decision 306-1 A).
DOT_LETTERS = ("bet", "gimel", "dalet", "kaf", "final kaf", "pe", "final pe", "tav")


def _fill(c):
    return c["area"] / ((c["x1"] - c["x0"]) * (c["y1"] - c["y0"]))


def _small_square(edition, marks):
    """The measure's note when a shewa's smaller mark fills its box like a square."""
    if edition not in SQUARE_FORMS:
        return None
    fills = [_fill(c) for c in marks]
    if max(fills) < SQUARE_FILL:
        return None
    return (
        f", but a square filling {max(fills):.2f} of its box, as the larger forms are"
    )


def letter_ink(comps, lx0, lx1, letter_height):
    """Return the ink component of the letter spanning lx0..lx1, or None.

    It is the tallest of the word's ink components (``comps``, found in its box widened
    by the page's letter height) that covers at least half the letter's range, lies
    mostly (``WITHIN``) in it, and is at least half the page's letter height.
    """
    best = None
    for c in comps:
        w, h = c["x1"] - c["x0"], c["y1"] - c["y0"]
        cover = min(c["x1"], lx1) - max(c["x0"], lx0)
        if (
            cover >= 0.5 * (lx1 - lx0)
            and cover >= WITHIN * w
            and h >= 0.5 * letter_height
            and (best is None or h > best["y1"] - best["y0"])
        ):
            best = c
    return best


def letter_foot(model, comps, ranges, letter_number):
    """The foot of a letter's ink (exclusive), or None where no letter's ink is found.

    It is the foot of the letter's own ink (``letter_ink``), or, where that is not found,
    as where the letter's range straddles two letters, the median foot of the ink of the
    word's other letters.
    """
    if comps is None:
        return None
    feet = [
        None if ink is None else ink["y1"]
        for ink in (
            letter_ink(comps, lx0, lx1, model["letter_height"]) for lx0, lx1 in ranges
        )
    ]
    own = feet[letter_number - 1]
    if own is not None:
        return own
    found = [foot for foot in feet if foot is not None]
    return float(np.median(found)) if found else None


def _median_in_range(ratios):
    if not ratios:
        return None
    scale = float(np.median(ratios))
    return scale if TYPE_RANGE[0] <= scale <= TYPE_RANGE[1] else None


def word_components(model, word):
    """The ink components of a word's box widened by the page's letter height, or None."""
    if not model["letter_height"]:
        return None
    return word_locator.box_components(
        model["gray"], word["box"], model["letter_height"]
    )


def type_scale(model, edition, word, ranges, comps):
    """Return the (height, width) scale of the type at a word of a Simanim edition.

    Each letter that has an entry in ``LETTER_HEIGHTS`` (``LETTER_WIDTHS``) is measured
    (``letter_ink``, in the word's ``comps``) against its own usual height (width) at the
    page's letter height. Each factor is the median over the word's letters, or None where
    no letter was measured or the median is outside ``TYPE_RANGE``.
    """
    if comps is None:
        return None, None
    page_height = model["letter_height"]
    heights, widths = LETTER_HEIGHTS[edition], LETTER_WIDTHS[edition]
    h_ratios, w_ratios = [], []
    for (lx0, lx1), letter in zip(ranges, word["letters"]):
        ink = letter_ink(comps, lx0, lx1, page_height)
        if ink is None:
            continue
        if letter in heights:
            h_ratios.append((ink["y1"] - ink["y0"]) / (page_height * heights[letter]))
        if letter in widths:
            w_ratios.append((ink["x1"] - ink["x0"]) / (page_height * widths[letter]))
    return _median_in_range(h_ratios), _median_in_range(w_ratios)


def _used(factor):
    """A factor of the type's scale as the dot rule uses it (``TYPE_NEAR``)."""
    if factor is None or TYPE_NEAR[0] <= factor <= TYPE_NEAR[1]:
        return 1.0
    return factor


def _type_note(height, width, scaled):
    """The measure's note on the type: the factors used and those not measured."""
    used = [
        f"{factor:.2f} {name}"
        for factor, name in ((height, "high"), (width, "wide"))
        if _used(factor) != 1.0
    ]
    note = f" in type {', '.join(used)} (scaled {scaled:.0f})" if used else ""
    missing = [
        name
        for factor, name in ((height, "height"), (width, "width"))
        if factor is None
    ]
    if len(missing) == 2:
        return note + ", type not measured"
    if missing:
        return note + f", type's {missing[0]} not measured"
    return note


def _dot_size(edition, area):
    """The size a dot's area has in an edition: "hazaq", "qal", or None between them."""
    qal_max, hazaq_min = DOT_AREAS[edition]
    if area >= hazaq_min:
        return "hazaq"
    if area <= qal_max:
        return "qal"
    return None


def _dot_shape(c):
    """The dot's shape, as the measure names it, and the share of its box it fills."""
    fill = _fill(c)
    if fill >= DOT_SQUARE_FILL:
        return "a square", fill
    if fill <= DOT_DIAMOND_FILL:
        return "a diamond", fill
    return "neither a square nor a diamond,", fill


def _dotlike(c, em):
    w, h = c["x1"] - c["x0"], c["y1"] - c["y0"]
    return (
        0.08 * em <= w <= 0.4 * em
        and 0.08 * em <= h <= 0.4 * em
        and 0.55 <= w / h <= 1.8
    )


def _crop_components(gray, y0, y1, x0, x1):
    y0, x0 = max(0, y0), max(0, x0)
    comps = geometry.components(gray[y0:y1, x0:x1] < geometry.INK)
    return [geometry.shift(c, y0, x0) for c in comps], (y0, y1, x0, x1)


def _box(c):
    return [int(c["x0"]), int(c["y0"]), int(c["x1"]), int(c["y1"])]


def read_shewa(gray, edition, band, pitch, em, lx0, lx1, bottom):
    """Return (form, measure, boxes) for the shewa under the letter spanning lx0..lx1.

    The reader looks no lower than ``bottom``, the foot of the word's box, so that the
    tile shows every mark it measures, and it pairs no dot that the edge of the place
    it looks cuts off.
    """
    lo, hi = band
    h = hi - lo + 1
    comps, (y0, y1, x0, x1) = _crop_components(
        gray,
        lo + int(0.5 * h),
        min(bottom, hi + int(0.75 * (pitch - h))),
        int(lx0 - 0.5 * em),
        int(lx1 + 0.5 * em),
    )
    dots = [
        c
        for c in comps
        if _dotlike(c, em)
        and c["cy"] >= hi - 0.3 * h
        and c["x0"] > x0
        and c["x1"] < x1
        and c["y1"] < y1
    ]
    pairs = []
    for a in dots:
        # A lower square that touches an accent below it: take the top of that component.
        dh = a["y1"] - a["y0"]
        for c in comps:
            if c is a or _dotlike(c, em):
                continue
            if 0 <= c["y0"] - a["y1"] <= 1.2 * dh and c["x0"] <= a["cx"] <= c["x1"]:
                top = c["pts"][c["pts"][:, 0] < c["y0"] + dh + 1]
                if top[:, 1].max() - top[:, 1].min() + 1 <= 1.6 * (a["x1"] - a["x0"]):
                    pairs.append(
                        (
                            a,
                            {
                                "area": int(len(top)),
                                "x0": int(top[:, 1].min()),
                                "x1": int(top[:, 1].max()) + 1,
                                "y0": c["y0"],
                                "y1": c["y0"] + dh + 1,
                                "cx": float(top[:, 1].mean()),
                                "cy": float(top[:, 0].mean()),
                            },
                        )
                    )
    for a in dots:
        for b in dots:
            if b["cy"] <= a["cy"]:
                continue
            dw = max(a["x1"] - a["x0"], b["x1"] - b["x0"])
            dh = max(a["y1"] - a["y0"], b["y1"] - b["y0"])
            if (
                abs(a["cx"] - b["cx"]) <= 0.5 * dw
                and 1.1 * dh <= b["cy"] - a["cy"] <= 3.2 * dh
            ):
                pairs.append((a, b))
    pairs = [
        p
        for p in pairs
        if lx0 - 0.25 * em <= (p[0]["cx"] + p[1]["cx"]) / 2 <= lx1 + 0.25 * em
    ]
    if not pairs:
        return "unreadable", "no pair of shewa-shaped dots under the letter", []
    centre = (lx0 + lx1) / 2
    a, b = min(pairs, key=lambda p: abs((p[0]["cx"] + p[1]["cx"]) / 2 - centre))
    areas = a["area"], b["area"]
    px0 = min(a["x0"], b["x0"])
    for c in comps:
        if c is a or c is b:
            continue
        w, ch = c["x1"] - c["x0"], c["y1"] - c["y0"]
        left_of_dots = c["x1"] <= px0 + 2 and px0 - c["x1"] <= 0.4 * em
        overlap = min(c["y1"], b["y1"]) - max(c["y0"], a["y0"]) > 0.3 * ch
        if left_of_dots and overlap and w >= 1.8 * ch and w >= 0.2 * em:
            measure = f"bar of area {c['area']} left of dots of areas {areas[0]} and {areas[1]}"
            return "other", measure, [_box(a), _box(b), _box(c)]
    resting_max, vocal_min = SHEWA_AREAS[edition]
    measure = f"areas {areas[0]} and {areas[1]}"
    if min(areas) >= vocal_min:
        return "vocal", measure, [_box(a), _box(b)]
    if max(areas) <= resting_max:
        small = _small_square(edition, (a, b))
        if small:
            return "unreadable", measure + small, [_box(a), _box(b)]
        return "resting", measure, [_box(a), _box(b)]
    return (
        "unreadable",
        measure + ", between the edition's two sizes",
        [_box(a), _box(b)],
    )


def read_dot(
    gray,
    edition,
    band,
    em,
    lx0,
    lx1,
    letter,
    bottom,
    scale=(None, None),
    one_size=False,
):
    """Return (form, measure, boxes) for the dot in the letter spanning lx0..lx1.

    The letter is one of ``DOT_LETTERS``; any other raises. The dot is inside the letter,
    its centre above ``bottom``, the foot of the letter's ink (``letter_foot``), or the dot
    is flagged unreadable where no foot is found. ``scale`` is the type's (height, width)
    scale at the word (``type_scale``); a factor that is None or near 1 (``TYPE_NEAR``) is
    taken as 1. Where the type has one size of dagesh (``one_size``), a dot found is
    UNDISTINGUISHED.
    """
    if letter not in DOT_LETTERS:
        raise ValueError(f"a dot site on {letter}, which has no dagesh qal")
    if bottom is None:
        return "unreadable", "letter's ink not found", []
    lo, hi = band
    h = hi - lo + 1
    comps, (y0, y1, x0, x1) = _crop_components(
        gray,
        lo,
        hi + 1,
        int(lx0 - 0.15 * em),
        int(lx1 + 0.15 * em),
    )
    cands = [
        c
        for c in comps
        if _dotlike(c, em)
        and c["y0"] > y0
        and c["y1"] < y1
        and c["x0"] > x0
        and c["x1"] < x1
        and lo + 0.15 * h <= c["cy"] <= hi - 0.1 * h
        and c["cy"] < bottom
    ]
    if not cands:
        return "unreadable", "no dot inside the letter", []
    target = (lx0 + lx1) / 2
    c = min(cands, key=lambda c: abs(c["cx"] - target))
    measure = f"area {c['area']}"
    if one_size:
        return UNDISTINGUISHED, measure, [_box(c)]
    height, width = scale
    scaled = c["area"] / (_used(height) * _used(width))
    measure += _type_note(height, width, scaled)
    size = _dot_size(edition, scaled)
    if size is None:
        return "unreadable", measure + ", between the edition's two sizes", [_box(c)]
    unscaled = _dot_size(edition, c["area"])
    if unscaled not in (None, size):
        note = f", {unscaled} size unscaled but {size} size scaled"
        return "unreadable", measure + note, [_box(c)]
    shape = "a square" if size == "hazaq" else "a diamond"
    if edition in SHAPE_EDITIONS:
        found, fill = _dot_shape(c)
        if found != shape:
            note = f", {size} size but {found} filling {fill:.2f} of its box"
            return "unreadable", measure + note, [_box(c)]
    return size, measure, [_box(c)]


def read_site(model, edition, word, site):
    """Read one site of a located word; ``site`` has letter_number, letter and mark."""
    if word["type"] not in (None, tiqqun.QERE_FONT):
        raise ValueError(f"unknown kind of type {word['type']!r}")
    qere_font = word["type"] == tiqqun.QERE_FONT
    ranges, found_by = word_locator.letter_ranges(
        model["gray"],
        word["band"],
        word["box"][0],
        word["box"][2],
        word["letters"],
        model["em"],
    )
    lx0, lx1 = ranges[site["letter_number"] - 1]
    if site["mark"] == SHEWA:
        form, measure, boxes = read_shewa(
            model["gray"],
            edition,
            word["band"],
            model["pitch"],
            model["em"],
            lx0,
            lx1,
            word["box"][3],
        )
        if qere_font:
            form = "unreadable"
            measure += QERE_FONT_SHEWA
    elif site["mark"] == DOT:
        comps = word_components(model, word)
        one_size = edition == "koren" or qere_font
        scale = (
            type_scale(model, edition, word, ranges, comps)
            if edition in DOT_AREAS and not one_size
            else (None, None)
        )
        form, measure, boxes = read_dot(
            model["gray"],
            edition,
            word["band"],
            model["em"],
            lx0,
            lx1,
            site["letter"],
            letter_foot(model, comps, ranges, site["letter_number"]),
            scale,
            one_size,
        )
        if qere_font:
            measure += QERE_FONT_DOT
    else:
        raise ValueError(f"unknown mark {site['mark']!r}")
    return {
        "edition_has": form,
        "measure": measure,
        "letter_x": [int(lx0), int(lx1)],
        "letters_by": found_by,
        "mark_boxes": boxes,
    }
