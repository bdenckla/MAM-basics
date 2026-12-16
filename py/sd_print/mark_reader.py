"""Read the printed form of a shewa or a dot at a located letter.

The Simanim Tanakh and the Simanim Tiqqun print a vocal shewa's two squares larger than a
resting shewa's, and a dagesh ḥazaq larger than a dagesh qal. Koren prints a vocal shewa
larger than a resting one, but one size of dagesh. The reader measures the area of each
mark (its ink pixels, gray level below 128, 8-connected) and compares it with the
edition's two sizes.

Its answers are "vocal" or "resting" for a shewa, "hazaq" or "qal" for a dot, and three
flags: "undistinguished" (a dot in Koren, which prints one size), "other" (a mark that is
neither, such as a ḥataf, whose bar stands beside the two dots) and "unreadable" (no
mark of the expected shape where the letter is, an area between the edition's sizes, or
a lightly printed mark, below).

The thresholds come from the areas measured on the first print pilot's 63 marks in
session 258, 2026-12-15, by this module's own way of measuring.

In the Simanim editions the larger forms are squares and the smaller ones round dots. A
lightly printed square keeps its shape but loses area: at Deuteronomy 22:12 in the
Simanim Tiqqun, a dagesh ḥazaq of 71 square pixels filled 0.99 of its box, where the
second pilot's 38 confirmed qal and resting marks in the two editions filled at most
0.89 of theirs. Scaling the edition's sizes by the dots nearby did not help there: the
two other dageshes on its line measured 146 and 163, and across the pilot such scaling
blurred the sizes it was meant to separate (session 262, 2026-12-16). So a mark that
measures the smaller size while filling ``SQUARE_FILL`` of its box is flagged unreadable.
"""

from sd_print import geometry
from sd_print import word_locator

# (largest resting area, smallest vocal area), in pixels at the scan's resolution.
SHEWA_AREAS = {
    "koren": (105, 130),
    "simanim-tanakh": (70, 82),
    "simanim-tiqqun": (70, 82),
}
# (largest qal area, smallest hazaq area). Koren prints one size of dagesh.
DOT_AREAS = {
    "simanim-tanakh": (80, 90),
    "simanim-tiqqun": (75, 90),
}
# The editions whose larger forms are squares, and the share of its box that a mark of
# the smaller size must fill to be taken for a lightly printed square.
SQUARE_FORMS = ("simanim-tanakh", "simanim-tiqqun")
SQUARE_FILL = 0.93
SHEWA, DOT = "shewa", "dot"
VAV = "vav"


def _fill(c):
    return c["area"] / ((c["x1"] - c["x0"]) * (c["y1"] - c["y0"]))


def _light_square(edition, marks):
    """The measure's note when a mark of the smaller size fills its box like a square."""
    if edition not in SQUARE_FORMS:
        return None
    fills = [_fill(c) for c in marks]
    if max(fills) < SQUARE_FILL:
        return None
    return f", but a square filling {max(fills):.2f} of its box: lightly printed?"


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
    px0, px1 = min(a["x0"], b["x0"]), max(a["x1"], b["x1"])
    for c in comps:
        if c is a or c is b:
            continue
        w, ch = c["x1"] - c["x0"], c["y1"] - c["y0"]
        beside = (c["x0"] >= px1 - 2 and c["x0"] - px1 <= 0.4 * em) or (
            c["x1"] <= px0 + 2 and px0 - c["x1"] <= 0.4 * em
        )
        overlap = min(c["y1"], b["y1"]) - max(c["y0"], a["y0"]) > 0.3 * ch
        if beside and overlap and w >= 1.8 * ch and w >= 0.2 * em:
            measure = f"bar of area {c['area']} beside dots of areas {areas[0]} and {areas[1]}"
            return "other", measure, [_box(a), _box(b), _box(c)]
    resting_max, vocal_min = SHEWA_AREAS[edition]
    measure = f"areas {areas[0]} and {areas[1]}"
    if min(areas) >= vocal_min:
        return "vocal", measure, [_box(a), _box(b)]
    if max(areas) <= resting_max:
        light = _light_square(edition, (a, b))
        if light:
            return "unreadable", measure + light, [_box(a), _box(b)]
        return "resting", measure, [_box(a), _box(b)]
    return (
        "unreadable",
        measure + ", between the edition's two sizes",
        [_box(a), _box(b)],
    )


def read_dot(gray, edition, band, em, lx0, lx1, letter):
    """Return (form, measure, boxes) for the dot in the letter spanning lx0..lx1.

    The dot is inside the letter, except in a vav: the Simanim editions have a vav's dot
    left of its stroke, so there the reader takes the dot nearest the stroke's left edge
    and none right of the stroke.
    """
    lo, hi = band
    h = hi - lo + 1
    comps, (y0, y1, x0, x1) = _crop_components(
        gray,
        lo,
        hi + 1,
        int(lx0 - (0.6 if letter == VAV else 0.15) * em),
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
        and (letter != VAV or c["cx"] <= lx1)
    ]
    if not cands:
        where = "left of the vav" if letter == VAV else "inside the letter"
        return "unreadable", f"no dot {where}", []
    target = lx0 if letter == VAV else (lx0 + lx1) / 2
    c = min(cands, key=lambda c: abs(c["cx"] - target))
    measure = f"area {c['area']}"
    if edition == "koren":
        return "undistinguished", measure, [_box(c)]
    qal_max, hazaq_min = DOT_AREAS[edition]
    if c["area"] >= hazaq_min:
        return "hazaq", measure, [_box(c)]
    if c["area"] <= qal_max:
        light = _light_square(edition, (c,))
        if light:
            return "unreadable", measure + light, [_box(c)]
        return "qal", measure, [_box(c)]
    return "unreadable", measure + ", between the edition's two sizes", [_box(c)]


def read_site(model, edition, word, site):
    """Read one site of a located word; ``site`` has letter_number, letter and mark."""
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
    elif site["mark"] == DOT:
        form, measure, boxes = read_dot(
            model["gray"], edition, word["band"], model["em"], lx0, lx1, site["letter"]
        )
    else:
        raise ValueError(f"unknown mark {site['mark']!r}")
    return {
        "printed": form,
        "measure": measure,
        "letter_x": [int(lx0), int(lx1)],
        "letters_by": found_by,
        "mark_boxes": boxes,
    }
