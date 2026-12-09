"""Present the dataset's availability marks in the near-Aleppo edition."""

from mb_cmn import bib_locales as tbn
from mb_misc import mb_html
from near_aleppo import aleppo_availability as aa
from near_aleppo.doc_page import verse_range_text
from py_misc import mwd_utils as mwdu
from render_wt import render_element as renel

MISSING_TEXT_CLASS = "near-aleppo-missing-text"
SPAN_TAG = "near-aleppo-availability-span"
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
        ranges = [
            (
                bounds[span["first_atom"] - 1][0],
                bounds[span["last_atom"] - 1][1],
                span["status"],
            )
            for span in spans
            if span["status"] != aa.EXTANT
        ]
        return _shade(sequence, ranges, 0, bcvt)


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


def _wrapper(contents, status):
    attrs = {"title": _TOOLTIP[aa.BEAM]} if status == aa.BEAM else {}
    return renel.mk_ren_el_tc_and_attr(SPAN_TAG, contents, attrs)


def _shade(sequence, ranges, offset, ref):
    result = []
    for element in sequence:
        reading = _element_text(element)
        end = offset + len(reading)
        if isinstance(element, str):
            result.extend(_shade_string(element, ranges, offset, end))
        else:
            tag = renel.get_ren_el_tag(element)
            if tag in _SCRIPTURE_CONTAINERS:
                contents = _shade(
                    renel.get_ren_el_contents(element), ranges, offset, ref
                )
                result.append({**element, "contents": contents})
            elif tag == "near-aleppo-kq-box":
                result.append(_shade_ruby(element, reading, ranges, offset, ref))
            else:
                result.append(element)
        offset = end
    return tuple(result)


def _shade_string(string, ranges, offset, end):
    start = 0
    for low, high, status in ranges:
        left, right = max(low, offset) - offset, min(high, end) - offset
        if left >= right:
            continue
        if start < left:
            yield string[start:left]
        fragment = string[left:right]
        text = fragment.strip()
        if text:
            leading = len(fragment) - len(fragment.lstrip())
            if leading:
                yield fragment[:leading]
            yield _wrapper(text, status)
            if trailing := fragment[leading + len(text) :]:
                yield trailing
        else:
            yield fragment
        start = right
    if start < len(string):
        yield string[start:]


def _shade_ruby(box, reading, ranges, offset, ref):
    bounds = aa.atom_bounds(reading)
    if not bounds:
        return box
    first, last = offset + bounds[0][0], offset + bounds[-1][1]
    for low, high, status in ranges:
        if low >= last or high <= first:
            continue
        if low <= first and high >= last:
            return _wrapper((box,), status)
        raise AssertionError(
            f"{ref}: an availability edge falls inside a boxed ketiv/qere"
        )
    return box
