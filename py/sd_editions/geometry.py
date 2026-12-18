"""Page geometry of a scanned edition: the text column, its lines and its runs of ink.

Everything here works on a page image as a numpy array of gray levels and knows nothing
of MAM's text. ``word_locator`` aligns what this module finds with MAM's atoms.

The measurements that the thresholds below rest on were made in session 258 on 2026-12-15,
on the pages of the first pilot's 24 words in Koren, the Simanim Tanakh and the
Simanim Tiqqun.
"""

from collections import deque

import numpy as np

# A pixel is ink when its gray level is below this, as in the first pilot's measurements.
INK = 128
# Ink whose dark pixels are mostly lighter than this is gray ink, such as the ketiv
# that the Simanim editions have in gray before its qere.
BLACK = 60


def runs(mask):
    """Return the (start, end) pairs of the true runs of a 1-D boolean array, end exclusive."""
    m = np.concatenate([[False], np.asarray(mask, dtype=bool), [False]])
    d = np.diff(m.astype(np.int8))
    return list(zip(np.nonzero(d == 1)[0].tolist(), np.nonzero(d == -1)[0].tolist()))


def smooth(values, width):
    width = max(1, int(width))
    return np.convolve(values, np.ones(width) / width, mode="same")


def _vertical_run_lengths(dark):
    """For each ink pixel, the length of the vertical run of ink it belongs to."""
    h, w = dark.shape
    down = np.zeros((h, w), dtype=np.int32)
    acc = np.zeros(w, dtype=np.int32)
    for y in range(h):
        acc = np.where(dark[y], acc + 1, 0)
        down[y] = acc
    total = down.copy()
    acc = np.zeros(w, dtype=np.int32)
    for y in range(h - 1, -1, -1):
        acc = np.where(dark[y], np.maximum(acc, down[y]), 0)
        total[y] = acc
    return total


def stroke_mask(dark):
    """Ink in long vertical runs: the letters' strokes, without vowels, dots or bars.

    The run length kept is set from the page's own commonest run length, so the mask does
    not depend on the scan's resolution.
    """
    vrl = _vertical_run_lengths(dark)
    vals = vrl[dark]
    vals = vals[(vals >= 8) & (vals <= 400)]
    if len(vals) == 0:
        raise ValueError("page has no ink")
    hist = smooth(np.bincount(vals, minlength=401).astype(float), 5)
    commonest = int(np.argmax(hist[10:200]) + 10)
    return vrl >= max(8, int(0.55 * commonest)), commonest


def column_blocks(stroke, dark):
    """Return the page's blocks of text, left to right, as (x0, x1) pairs."""
    h, w = stroke.shape
    prof = smooth(stroke[int(0.04 * h) : int(0.96 * h)].sum(axis=0).astype(float), 25)
    center = prof[int(0.25 * w) : int(0.75 * w)]
    if not (center > 0).any():
        raise ValueError("no text in the middle of the page")
    threshold = 0.2 * np.median(center[center > 0])
    blocks = [r for r in runs(prof > threshold) if r[1] - r[0] > 0.12 * w]
    if not blocks:
        raise ValueError("no block of text found")
    return blocks


# A block of the Simanim Tiqqun's pointed side has at least this share of the marks per
# stroke of the most pointed block; an unpointed block, in session 262's look at its pages,
# had at most 0.67 of it.
POINTED_SHARE = 0.8


def text_column(stroke, dark, pointed_of_two):
    """Return the (x0, x1) of the text to read, which may span two columns.

    A page in two columns is read across each line, right column then left, on every
    two-column page that session 262 looked at, 2026-12-16: the song of Deuteronomy 32
    in Koren, the Simanim Tanakh and the Simanim Tiqqun, and Psalms, Proverbs and Job in
    the Simanim Tanakh, all set in hemistichs. So the text is the span of all the page's
    blocks. Marginal notes and verse numbers are too narrow to be blocks.

    With ``pointed_of_two`` (the Simanim Tiqqun, which has a pointed and an unpointed
    side), the block with the most ink outside the letters' strokes, that is with vowels
    and accents, is on the pointed side, and so is each block next to it with almost as
    much; the text is their span.
    """
    blocks = column_blocks(stroke, dark)
    if not pointed_of_two:
        return blocks[0][0], blocks[-1][1]

    def marks_per_stroke(block):
        s = stroke[:, block[0] : block[1]].sum()
        return (dark[:, block[0] : block[1]].sum() - s) / max(1, s)

    shares = [marks_per_stroke(b) for b in blocks]
    best = int(np.argmax(shares))
    first = last = best
    while first > 0 and shares[first - 1] >= POINTED_SHARE * shares[best]:
        first -= 1
    while last + 1 < len(blocks) and shares[last + 1] >= POINTED_SHARE * shares[best]:
        last += 1
    return blocks[first][0], blocks[last][1]


# With ``rescue`` (``_rescue``): a dropped line is in the page's type if its core is at
# least this share of the page's median core. The Simanim Tanakh's running heads are at
# 0.71 to 0.79 of it on printed pages 60, 1084 and 1097, and stay out.
CORE_SHARE = 0.9
# A line whose band is under this share of the median core is only its letters' roofs.
THIN = 0.4
# Rows whose ink is under this share of the reference strength are blank.
BLANK = 0.02
# A short line's band is the rows whose ink exceeds this share of its letters' level.
BODY = 0.2
# A short line's band is at least this share of the median core and at most this many
# times the median band.
SHORT_MIN = 0.75
SHORT_MAX = 1.3
# The ruled line under a running head (``head_rule``) is one run of ink across at least
# this share of the column, in a window of this many rows, in this top share of the page.
RULE_SHARE = 0.5
RULE_ROWS = 15
RULE_TOP = 0.2


def head_rule(dark, x0, x1):
    """Return the last row of the ruled line under the page's running head, or None.

    The Simanim Tanakh has its running head, the book's name, above a ruled line that runs
    across the column. The head is in letters about as tall as the text's, spaced apart, so
    it can look like a short line of text (``_rescue``). No line of letters has one run of
    ink across half the column, since its letters have gaps between them. The window of
    rows lets a rule that the scan has tilted, or that a ruled line's ornament has curled,
    count as one run. Session 295d found the rule this way, with these settings, on twelve
    of the edition's pages, 2026-12-18.
    """
    top = dark[: int(RULE_TOP * dark.shape[0]), x0:x1]
    if top.shape[0] <= RULE_ROWS:
        return None
    filled = np.concatenate(
        [np.zeros((1, top.shape[1]), dtype=np.int32), np.cumsum(top, 0)]
    )
    windows = filled[RULE_ROWS:] - filled[:-RULE_ROWS] > 0
    need = RULE_SHARE * (x1 - x0)
    # The last window that holds the rule starts on the rule's last row.
    for y in np.nonzero(windows.sum(axis=1) >= need)[0][::-1]:
        if max(b - a for a, b in runs(windows[y])) >= need:
            return int(y)
    return None


def text_lines(stroke, x0, x1, commonest, rescue=False, head_rule_row=None):
    """Return the column's lines of letters, top to bottom, each with its band of rows.

    A line's band (``lo`` to ``hi``) holds its letters from their tops to their baseline;
    vowels and accents lie outside it. Lines in a smaller type, such as notes at the foot
    of a Simanim Tiqqun page, are dropped.

    With ``rescue``, two kinds of line that the test of height drops are kept (``_rescue``),
    but none at or above ``head_rule_row``, the ruled line under a running head
    (``head_rule``). Ben chose this for the Simanim Tanakh on 2026-12-18 (his 296-7 A): its
    Psalms had lines holding only הללו יה that got no box, and a page of Psalm 119 on which
    five lines were dropped.
    """
    sp = smooth(stroke[:, x0:x1].sum(axis=1).astype(float), max(3, commonest // 4))
    peaks = []
    for y in range(1, len(sp) - 1):
        if sp[y] > 0 and sp[y] >= sp[y - 1] and sp[y] > sp[y + 1]:
            if peaks and y - peaks[-1] < 0.9 * commonest:
                if sp[y] > sp[peaks[-1]]:
                    peaks[-1] = y
                continue
            peaks.append(y)
    if not peaks:
        raise ValueError("no lines found")
    strengths = np.array([sp[p] for p in peaks])
    peak_ref = float(np.median(np.sort(strengths)[-max(1, len(strengths) // 2) :]))
    bands = []
    for p in peaks:
        if sp[p] < 0.25 * peak_ref:
            continue
        lo = p
        while lo > 0 and sp[lo - 1] > 0.2 * sp[p]:
            lo -= 1
        hi = p
        while hi < len(sp) - 1 and sp[hi + 1] > 0.2 * sp[p]:
            hi += 1
        bands.append(
            {"peak": p, "lo": lo, "hi": hi, "strength": float(sp[p]), "core": (lo, hi)}
        )
    bands.sort(key=lambda b: b["lo"])
    lines = []
    for b in bands:
        if lines and b["lo"] <= lines[-1]["hi"]:
            last = lines[-1]
            last["lo"], last["hi"] = min(last["lo"], b["lo"]), max(last["hi"], b["hi"])
            if b["strength"] > last["strength"]:
                last["strength"], last["peak"] = b["strength"], b["peak"]
                last["core"] = b["core"]
        else:
            lines.append(dict(b))
    ref = float(np.median([l["strength"] for l in lines]))
    lines = [l for l in lines if l["strength"] >= 0.08 * ref]
    strong = [l for l in lines if l["strength"] >= 0.5 * ref]
    height = float(np.median([l["hi"] - l["lo"] for l in strong]))
    kept = [l for l in lines if l["hi"] - l["lo"] >= 0.75 * height]
    if rescue:
        below = [l for l in lines if head_rule_row is None or l["lo"] > head_rule_row]
        kept = _rescue(sp, below, kept, strong, height, peak_ref)
    # A line's core is the band of its strongest peak alone (``_rescue``).
    return [{k: v for k, v in l.items() if k != "core"} for l in kept]


def _rescue(sp, lines, kept, strong, height, peak_ref):
    """Return ``kept`` with two kinds of dropped line from ``lines`` added, top to bottom.

    The test of height compares a line's band with the median band of the page's strong
    lines. A band runs from a line's peak to where the row profile falls to 0.2 of that
    peak, and a line's peaks are merged, so a line with many descenders has a taller band.
    On the Simanim Tanakh's printed page 1097, in Psalm 119, so many lines had one that
    the median rose by half, and five ordinary lines, among them the page's first, fell
    below 0.75 of it; the alignment then ran out of step on the whole page. So:

    1. A dropped line is kept if its core, the band of its strongest peak alone, is at
       least ``CORE_SHARE`` of the median core of the strong lines: its letters are as tall
       as the page's. Since a dropped line's band, and so its core, is under 0.75 of the
       median band, this can happen only on a page whose median band is more than 1.2
       times its median core, as on page 1097, and not on a page whose bands are as usual.
    2. A line holding few letters, such as one holding only הללו יה, has a profile whose
       strongest rows are its letters' roofs, the he's roof above all: its other rows fall
       short of 0.25 of the page's reference strength and start no band, so its band is
       only its roofs, under ``THIN`` of the median core. Such a line's band is taken
       again, from its peak, by the level of its own letters: the median of its rows from
       the peak down to where its ink ends (``BLANK`` of the reference strength), and the
       band is the run of rows around the peak above ``BODY`` of that level, as a full
       line's band is the run above 0.2 of its peak. It is kept if that band is between
       ``SHORT_MIN`` of the median core and ``SHORT_MAX`` of the median band and meets no
       kept line.

    A line in a smaller type, such as a note, passes neither test. The Simanim Tanakh's
    running head, its letters about as tall as the text's and spaced apart, can pass the
    second; ``text_lines`` passes only the lines below the ruled line under it. A line that
    passed the test of height keeps its band, so a page with no dropped line of these two
    kinds comes out as before.
    """
    core = float(np.median([l["core"][1] - l["core"][0] for l in strong]))
    kept = list(kept)
    dropped = [l for l in lines if not any(l is k for k in kept)]
    for l in dropped:
        if l["core"][1] - l["core"][0] >= CORE_SHARE * core:
            kept.append(l)
    rescued = []
    for l in dropped:
        if any(l is k for k in kept) or l["hi"] - l["lo"] >= THIN * core:
            continue
        p = end = l["peak"]
        while end < len(sp) - 1 and sp[end + 1] > BLANK * peak_ref:
            end += 1
        level = BODY * float(np.median(sp[p : end + 1]))
        lo = hi = p
        while lo > 0 and sp[lo - 1] > level:
            lo -= 1
        while hi < len(sp) - 1 and sp[hi + 1] > level:
            hi += 1
        if not SHORT_MIN * core <= hi - lo <= SHORT_MAX * height:
            continue
        if any(k["lo"] <= hi and lo <= k["hi"] for k in kept + rescued):
            continue
        rescued.append({**l, "lo": lo, "hi": hi})
    return sorted(kept + rescued, key=lambda l: l["lo"])


def line_pieces(gray, lines, x0, x1, min_gap):
    """Return the runs of ink of each line, right to left, merged across gaps below ``min_gap``.

    Gray ink (see ``BLACK``) is left out. Each piece records the gap to the next piece
    on its line, or None at the line's end.
    """
    dark = gray < INK
    pieces = []
    for li, line in enumerate(lines):
        band = dark[line["lo"] : line["hi"] + 1, x0:x1]
        merged = []
        for a, b in runs(band.sum(axis=0) > 0):
            if merged and a - merged[-1][1] < min_gap:
                merged[-1] = (merged[-1][0], b)
            else:
                merged.append((a, b))
        merged.reverse()
        kept = []
        gband = gray[line["lo"] : line["hi"] + 1]
        for a, b in merged:
            seg = gband[:, a + x0 : b + x0]
            n_ink = int((seg < INK).sum())
            if n_ink and (seg < BLACK).sum() / n_ink < 0.5:
                continue
            kept.append((a + x0, b + x0))
        for k, (a, b) in enumerate(kept):
            gap = kept[k][0] - kept[k + 1][1] if k + 1 < len(kept) else None
            pieces.append(
                {"line": li, "x0": a, "x1": b, "gap_after": gap, "first": k == 0}
            )
    return pieces


def components(mask):
    """Return the 8-connected components of a small boolean array, with their pixels."""
    h, w = mask.shape
    seen = np.zeros_like(mask, dtype=bool)
    out = []
    ys, xs = np.nonzero(mask)
    for y, x in zip(ys.tolist(), xs.tolist()):
        if seen[y, x]:
            continue
        queue = deque([(y, x)])
        seen[y, x] = True
        pts = []
        while queue:
            cy, cx = queue.popleft()
            pts.append((cy, cx))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = cy + dy, cx + dx
                    if (
                        0 <= ny < h
                        and 0 <= nx < w
                        and mask[ny, nx]
                        and not seen[ny, nx]
                    ):
                        seen[ny, nx] = True
                        queue.append((ny, nx))
        arr = np.array(pts)
        out.append(
            {
                "area": len(pts),
                "pts": arr,
                "y0": int(arr[:, 0].min()),
                "x0": int(arr[:, 1].min()),
                "y1": int(arr[:, 0].max()) + 1,
                "x1": int(arr[:, 1].max()) + 1,
                "cy": float(arr[:, 0].mean()),
                "cx": float(arr[:, 1].mean()),
            }
        )
    return out


def shift(component, dy, dx):
    """Move a component found in a crop into page coordinates."""
    moved = dict(component)
    moved["pts"] = component["pts"] + np.array([dy, dx])
    for key, d in (
        ("y0", dy),
        ("y1", dy),
        ("cy", dy),
        ("x0", dx),
        ("x1", dx),
        ("cx", dx),
    ):
        moved[key] = component[key] + d
    return moved
