"""Present the dataset's availability marks in the near-Aleppo edition."""

from itertools import groupby

from mb_cmn import bib_locales as tbn
from mb_misc import mb_html
from near_aleppo import aleppo_availability as aa
from near_aleppo.doc_page import verse_range_text
from py_misc import mwd_utils as mwdu
from render_wt import render_element as renel

MISSING_TEXT_CLASS = "near-aleppo-missing-text"
SPAN_TAG = "near-aleppo-availability-span"
BEAM_TOOLTIP_TAG = "near-aleppo-beam-tooltip"
_TOOLTIP = {
    aa.EXTANT: "Aleppo Codex extant",
    aa.BEAM: "Aleppo Codex partly extant (BEAM)",
    aa.MISSING: "Aleppo Codex missing",
}
_LAYOUT = {
    "ren-tag-thin-space": "",
    "ren-tag-no-break-space": " ",
    "ren-tag-octo-space": " ",
    "mam-spi-pe": " ",
    "mam-spi-samekh": " ",
    "mam-spi-invnun": " ",
    "mam-br-after-pe": " ",
    "near-aleppo-body-space": " ",
}
_SCRIPTURE_CONTAINERS = {
    "mam-doc",
    "mam-implicit-maqaf",
    "mam-kq-k",
    "mam-kq-q",
    "mam-kq-k-velo-q-maq",
    "mam-letter-hung",
    "mam-letter-large",
    "mam-letter-small",
    BEAM_TOOLTIP_TAG,
}


class BookPresentation:
    """Banner, verse number and Scripture styling for one book39."""

    def __init__(self, bkid, book39, entry):
        self.status = entry["status"]
        runs = list(aa.verse_runs(book39, entry))
        self.runs = [run for run, _ in runs]
        self.verses = {
            tbn.mk_bcvtmam(bkid, int(chapter), int(verse)): run
            for run, refs in runs
            for chapter, verse in refs
        }

    def banner(self):
        """Give the book status and the missing or partly missing stretches."""
        sentence = {
            aa.EXTANT: "Aleppo Codex extant throughout this book.",
            aa.BEAM: "Aleppo Codex partly extant in this book.",
            aa.MISSING: "Aleppo Codex missing throughout this book.",
        }[self.status]
        parts = [mb_html.span(sentence, {"class": "availability-book-status"})]
        if self.status == aa.BEAM:
            for status, label in (
                (aa.MISSING, "Missing"),
                (aa.BEAM, "Partly missing"),
            ):
                ranges = [
                    verse_range_text(run["first"], run["last"])
                    for run in self.runs
                    if run["status"] == status
                ]
                if ranges:
                    parts.extend((" ", label + " at " + ", ".join(ranges) + "."))
        return mb_html.para(parts, {"class": "near-aleppo-availability-banner"})

    def verse_presentation(self, bcvt):
        status = self.verses[bcvt]["status"]
        return mwdu.VersePresentation(
            f"near-aleppo-availability-{status}",
            _TOOLTIP[status],
            MISSING_TEXT_CLASS if status == aa.MISSING else None,
        )

    def transform_verse(self, bcvt, sequence):
        """Decorate the in-memory E cell after the renderer has formed note lemmas."""
        spans = self.verses[bcvt].get("atom_spans")
        if spans is None:
            return sequence
        bounds = aa.atom_bounds(_text(sequence))
        if len(bounds) != spans[-1]["last_atom"]:
            raise AssertionError(
                f"{bcvt}: rendered Scripture has {len(bounds)} atoms, "
                f"availability covers {spans[-1]['last_atom']}"
            )
        beam_ranges = [
            (
                bounds[span["first_atom"] - 1][0],
                bounds[span["last_atom"] - 1][1],
            )
            for span in spans
            if span["status"] == aa.BEAM
        ]
        sequence = _wrap_ranges(sequence, beam_ranges, 0, bcvt, _beam_tooltip)
        missing_ranges = []
        for highlighted, group in groupby(
            spans, lambda span: span["status"] in (aa.MISSING, aa.BEAM)
        ):
            if highlighted:
                run = list(group)
                missing_ranges.append(
                    (
                        bounds[run[0]["first_atom"] - 1][0],
                        bounds[run[-1]["last_atom"] - 1][1],
                    )
                )
        return _wrap_ranges(sequence, missing_ranges, 0, bcvt, _missing_text)


def _ruby_reading(box):
    """Project one reading from the boxed ruby, reading the qere at body-only sites."""
    (ruby,) = renel.get_ren_el_contents(box)
    baseline, opening, annotation, closing = renel.get_ren_el_contents(ruby)
    (qere,) = renel.get_ren_el_contents(annotation)
    if (
        renel.get_ren_el_tag(ruby) != "near-aleppo-kq"
        or renel.get_ren_el_tag(annotation) != "near-aleppo-kq-q"
        or any(
            renel.get_ren_el_tag(el) != "near-aleppo-kq-rp" for el in (opening, closing)
        )
    ):
        raise AssertionError(
            "Unexpected near-Aleppo ruby shape in availability renderer"
        )
    if (
        renel.get_ren_el_tag(baseline) == "mam-kq-k"
        and renel.get_ren_el_attr(baseline)["title"] == "Ketiv"
    ):
        return baseline
    if renel.get_ren_el_tag(qere) == "mam-kq-q":
        return qere
    raise AssertionError("Near-Aleppo ruby lacks a Scripture reading")


def _element_text(element):
    if isinstance(element, str):
        return element
    tag = renel.get_ren_el_tag(element)
    if tag in _SCRIPTURE_CONTAINERS:
        return _text(renel.get_ren_el_contents(element))
    if tag in _LAYOUT:
        return _LAYOUT[tag]
    if tag == "near-aleppo-kq-box":
        return _element_text(_ruby_reading(element))
    raise AssertionError(f"Unknown availability render tag {tag!r}")


def _text(sequence):
    return "".join(_element_text(element) for element in sequence)


def _beam_tooltip(contents):
    return renel.mk_ren_el_tc_and_attr(
        BEAM_TOOLTIP_TAG, contents, {"title": _TOOLTIP[aa.BEAM]}
    )


def _missing_text(contents):
    return renel.mk_ren_el_tc(SPAN_TAG, contents)


def _wrap_ranges(sequence, ranges, offset, ref, wrap):
    if not ranges:
        return sequence
    result = []
    pieces = _pieces(sequence, ranges, offset, ref, wrap)
    for interval, group in groupby(pieces, key=lambda piece: piece[0]):
        contents = tuple(element for _, element in group)
        if interval is None:
            result.extend(contents)
        else:
            result.append(wrap(contents))
    return tuple(result)


def _pieces(sequence, ranges, offset, ref, wrap):
    for element in sequence:
        reading = _element_text(element)
        end = offset + len(reading)
        if isinstance(element, str):
            yield from _string_pieces(element, ranges, offset, end)
        else:
            yield _element_piece(element, reading, ranges, offset, end, ref, wrap)
        offset = end


def _string_pieces(string, ranges, offset, end):
    start = 0
    for low, high in ranges:
        left, right = max(low, offset) - offset, min(high, end) - offset
        if left >= right:
            continue
        if start < left:
            yield None, string[start:left]
        yield (low, high), string[left:right]
        start = right
    if start < len(string):
        yield None, string[start:]


def _element_piece(element, reading, ranges, start, end, ref, wrap):
    tag = renel.get_ren_el_tag(element)
    if tag == "near-aleppo-kq-box":
        return _ruby_interval(reading, ranges, start, ref), element
    for low, high in ranges:
        if high <= start or low >= end:
            continue
        if low <= start and end <= high:
            return (low, high), element
        # Keep a note or formatting element whole when a highlight edge is inside it.
        assert tag in _SCRIPTURE_CONTAINERS, (ref, tag)
        contents = _wrap_ranges(
            renel.get_ren_el_contents(element), ranges, start, ref, wrap
        )
        return None, {**element, "contents": contents}
    return None, element


def _ruby_interval(reading, ranges, offset, ref):
    bounds = aa.atom_bounds(reading)
    if not bounds:
        return None
    first, last = offset + bounds[0][0], offset + bounds[-1][1]
    for low, high in ranges:
        if low >= last or high <= first:
            continue
        if low <= first and high >= last:
            return low, high
        raise AssertionError(
            f"{ref}: an availability edge falls inside a boxed ketiv/qere"
        )
    return None
