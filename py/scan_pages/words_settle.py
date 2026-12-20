"""One label per word in the word index: sure, likely, unsure or not found (Ben's 313-5 A).

doc/scan-pages.md, "Word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun",
5.8, is the design. The word locator and OCR (``words_ocr``) each put a page's words in
places of their own; this module settles, for every slot, where its word is and how sure that
is, and the word file keeps only the result: a label, a box, and for an unsure word a second
place. Session 313b measured the rules on the three editions on 2026-12-20 and looked at
samples of every kind of word on the scans (section 11).

1. A box drawn by eye on the scan (``words.read_verdicts``): sure.
2. The locator's box, where OCR's box has its centre inside it: sure. Where the locator's box
   was judged doubtful on the scan, both boxes are only candidates.
3. The locator's box alone, where the locator has no doubt of its own: likely. Where it has
   (its flags on the word or the page, ``words_locate``), it is a candidate.
4. Two boxes apart, or OCR's alone: candidates. No box: not found.
5. The order test: the nearest sure words before and after a word bound where it can stand.
   Where exactly one candidate passes, likely.
6. The letter test, at an unsure word and one that the order test placed: OCR's letters
   inside each candidate box are scored against the word's. One box wins, or a lone box is
   confirmed: likely. Two overlapping boxes that each hold part of the word, as at עד, where
   the locator's box holds only the ayin and OCR's is cut off below: likely, at their union.
7. On a page where fewer than half the words are sure, a likely word that the letters did
   not support is unsure.

An unsure word keeps its candidates, at most two. A box judged wrong on the scan is never a
candidate.
"""

import statistics

from scan_pages import words
from scan_pages import words_ocr

SURE, LIKELY, UNSURE, NOT_FOUND = (
    words.SURE,
    words.LIKELY,
    words.UNSURE,
    words.NOT_FOUND,
)
# The letter test: a box wins with a score of at least LOW and a lead of MARGIN; a lone box
# is confirmed at ONE_BOX; two overlapping boxes both hold the word at READS.
LOW, MARGIN, ONE_BOX, READS = 0.5, 0.25, 0.6, 0.75
# The line pitch assumed on a page with fewer than two lines of boxes, in pixels.
PITCH = 170
_UNDECIDED = "?"


def _centre(box):
    return (box[0] + box[2]) / 2, (box[1] + box[3]) / 2


def _before(a, b, pitch):
    """Whether box a comes before box b in reading order: right to left on one line (centres
    within half a pitch), lines top to bottom."""
    (ax, ay), (bx, by) = _centre(a), _centre(b)
    if abs(ay - by) < 0.5 * pitch:
        return ax > bx
    return ay < by


def _pitch(boxes):
    """The page's line pitch, from the centres of the locator's boxes."""
    ys = sorted({(b[1] + b[3]) / 2 for b in boxes})
    gaps = [b - a for a, b in zip(ys, ys[1:]) if b - a > 20]
    return statistics.median(gaps) if gaps else PITCH


def _on_other_word(box, k, sure):
    """Whether a box's centre lies in another slot's sure box, which holds another word."""
    x, y = _centre(box)
    return any(j != k and s[0] <= x <= s[2] and s[1] <= y <= s[3] for j, s in sure)


def _overlap(a, b):
    return min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1])


def _union(a, b):
    return [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]


def _first(slot):
    """Steps 1 to 4 for one slot: (label, why, box or candidates)."""
    if slot["eye"] is not None:
        return SURE, "checked by eye", slot["eye"]
    own, ocr = slot["locator"], slot["ocr"]
    agree = own is not None and ocr is not None and words_ocr.centre_inside(ocr, own)
    if slot["wrong"]:
        # A box judged wrong on the scan is no place, and OCR's box inside it is none either.
        if ocr is not None and not agree:
            return _UNDECIDED, "judged wrong; OCR elsewhere", [ocr]
        return NOT_FOUND, "judged wrong; no other place", None
    if slot["judged_doubt"]:
        # A box judged doubtful on the scan is only a candidate, even where OCR agrees.
        return _UNDECIDED, "judged doubtful", [b for b in (own, ocr) if b is not None]
    if agree:
        return SURE, "both agree", own
    if own is not None and ocr is None:
        if slot["doubt"]:
            return _UNDECIDED, "locator only, in doubt", [own]
        return LIKELY, "locator only, no doubt", own
    if own is not None:
        return _UNDECIDED, "the two apart", [own, ocr]
    if ocr is not None:
        return _UNDECIDED, "OCR only", [ocr]
    return NOT_FOUND, "no place", None


def _order(classes, pitch):
    """Step 5, in place, on every undecided slot."""
    sure = [(k, c[2]) for k, c in enumerate(classes) if c[0] == SURE]
    for k, c in enumerate(classes):
        if c[0] != _UNDECIDED:
            continue
        prev = next((b for j, b in reversed(sure) if j < k), None)
        nxt = next((b for j, b in sure if j > k), None)
        passing = [
            b
            for b in c[2]
            if (prev is None or _before(prev, b, pitch))
            and (nxt is None or _before(b, nxt, pitch))
            and not _on_other_word(b, k, sure)
        ]
        if len(passing) == 1 and (prev is not None or nxt is not None):
            c[:] = [LIKELY, c[1] + "; order picks one", passing[0]]
        else:
            c[:] = [
                UNSURE,
                c[1]
                + ("; order cannot choose" if passing else "; order rules all out"),
                None,
            ]


def _settle(label, why, box, scored, want):
    """Step 6 for one slot: its (label, why, box), given its candidates' letter scores."""
    scored = sorted(scored, key=lambda c: -c[2])
    if len(scored) >= 2:
        best, other = scored[0], scored[1]
        won = best[2] >= LOW and best[2] - other[2] >= MARGIN
        if (
            label != LIKELY
            and not won
            and min(best[2], other[2]) >= LOW
            and _overlap(best[0], other[0])
            and max(len(best[1]), len(other[1])) <= len(want) + 1
        ):
            return (
                LIKELY,
                "two overlapping parts of the word; their union",
                _union(best[0], other[0]),
            )
        if not won and other[2] >= READS and _overlap(best[0], other[0]):
            if label == LIKELY:
                return label, why, box
            narrow = min(scored[:2], key=lambda c: c[0][2] - c[0][0])
            return LIKELY, "two overlapping boxes, both hold the word", narrow[0]
        if label == LIKELY:
            if won and best[0] != box:
                return UNSURE, why + "; letters pick the other", None
            return label, why + ("; letters agree" if won else ""), box
        if won:
            return LIKELY, "two places; letters pick one", best[0]
        return UNSURE, "two places; letters cannot choose", None
    if len(scored) == 1:
        if label == LIKELY:
            return label, why, box
        if scored[0][2] >= ONE_BOX:
            return LIKELY, "one place; letters confirm", scored[0][0]
        return UNSURE, "one place; letters do not confirm", None
    return label, why, box


def settle_page(slots, ocr):
    """Label every slot of a page; return [(label, why, box, other), ...] in the slots' order.

    Each slot is a dict: ``locator``, the locator's box, or None where it placed none;
    ``wrong`` and ``judged_doubt``, whether the slot's box was judged wrong or doubtful on the
    scan (``words.read_verdicts``); ``doubt``, whether the locator or its page doubts the box;
    ``ocr``, OCR's box
    (``words_ocr.counted``), or None; ``eye``, a box drawn on the scan by eye, or None;
    ``letters``, the atom's letters as MAM has them. ``ocr`` is ``Reader.read_page``'s
    result, or None where OCR failed, so that no letter test runs.
    """
    pitch = _pitch([s["locator"] for s in slots if s["locator"] is not None])
    firsts = [list(_first(slot)) for slot in slots]
    candidates = [
        c[2] if c[0] == _UNDECIDED else ([c[2]] if c[0] == LIKELY else [])
        for c in firsts
    ]
    _order(firsts, pitch)
    sure = sum(c[0] == SURE for c in firsts)
    weak_page = sure < 0.5 * len(slots)
    out = []
    for slot, (label, why, box), cands in zip(slots, firsts, candidates):
        tested = label == UNSURE or (label == LIKELY and "order picks" in why)
        if tested and ocr is not None:
            want = words_ocr.letters_of(slot["letters"])
            scored = []
            for b in cands:
                read = words_ocr.letters_in(ocr, b)
                scored.append((b, read, words_ocr.letter_score(want, read)))
            label, why, box = _settle(label, why, box, scored, want)
        if weak_page and label == LIKELY and "letters" not in why:
            label, why, box = UNSURE, "page mostly unsure; " + why, None
        other = None
        if label == UNSURE:
            box = cands[0] if cands else None
            other = cands[1] if len(cands) > 1 else None
            if box is None:
                label = NOT_FOUND
        out.append((label, why, box, other))
    return out
