"""Exports helpers for "MAM with doc" """

from collections.abc import Callable
from dataclasses import dataclass, field
import enum
import re
from urllib.parse import quote

from mam_intro import gershayim, typed_marks
from mb_cmn import hebrew_verse_numerals as hvn
from render_wt import render_element as renel
from mb_misc import verse_and_friends as vaf
from mb_cmn import bib_locales as tbn
from py_misc import ren_html_for_renel as hfr
from mb_misc import mb_html
from mb_cmn import shrink
from mb_cmn import my_utils


@dataclass
class VerseNdd:
    """Holds a cvt, a nondoc veraf & a doc veraf."""

    bcvt: tuple
    nondoc_veraf: vaf.VerseAndFriends
    doc_veraf: vaf.VerseAndFriends


def mk_table(rows, doc_presentation=None):
    """Make a 3-column table for cv, verse, & doc, or for verse, cv, & doc if the
    presentation has the docs on the right."""
    docs_on_right = doc_presentation is not None and doc_presentation.docs_on_right
    style_statements = (
        # 'max-width: 40em',
        "table-layout: fixed",
        "text-align: justify",
    )
    attr = {
        "class": "border-collapse",
        "style": "; ".join(style_statements),
        "lang": "hbo",
        "dir": "ltr" if docs_on_right else "rtl",
    }
    widths = (46, 8, 46) if docs_on_right else (8, 46, 46)
    cols = tuple(
        mb_html.col({"span": "1", "style": f"width: {width}%;"}) for width in widths
    )
    colgroup = mb_html.colgroup(cols)
    return mb_html.table((colgroup, *rows), attr)


def mk_chapter_heading_level_2(chnu):
    """Make a heading of level 2 containing the Hebrew chapter number."""
    he_ch_str = hvn.INT_TO_STR_DIC[chnu]
    return mb_html.heading_level_2("פרק " + he_ch_str, _h2_attr)


# The class's rules, in py/mb_misc/styles_mam_with_doc.css, keep the heading at the
# top of the window while its chapter scrolls under it. The heading has no lang="hbo":
# its Hebrew has no point or accent, so it keeps the browser's default Hebrew font
# rather than the pointed-Hebrew font that lang="hbo" selects.
_h2_attr = {
    "class": "mam-chapter-heading",
    "dir": "rtl",
}


def mgketer_dot_org(bk39id, chnu):
    """Make a paragraph containing an mgketer.org anchor."""
    bknu = tbn.get_bknu(bk39id)
    href = f"https://www.mgketer.org/mikra/{bknu}/{chnu}/1/mg/106"
    attr = {"href": href, "target": "_blank"}
    anchor = mb_html.anchor(f"mgketer.org {bknu} {chnu}", attr)
    return mb_html.para(anchor)


@dataclass
class HtmlForVerse:
    """Holds a main HTML row, and maybe a "big doc" HTML div."""

    rows_for_main_page: dict
    div_for_bido_page: dict = None  # bido: big doc


@dataclass(frozen=True)
class VersePresentation:
    """Optional verse-number and text styling supplied by an edition."""

    number_class: str
    tooltip: str
    text_class: str | None = None

    def text_attrs(self):
        return {"class": self.text_class} if self.text_class else None


@dataclass(frozen=True)
class DocPresentation:
    """Optional contents, attributes and links of the doc-notes, supplied by an edition.

    part_html takes a doc-part's bcvt, the doc-part as rendered, and its HTML as
    MAM-with-doc has it, and returns the edition's HTML for it.  docs_attrs are the
    attributes of each element that holds doc-notes.  lemma_attrs are those of a lemma,
    which links to its doc-note in the edition at the relative address link_base, whose
    pages have the same names and ids.  With docs_on_right, the column of doc-notes is the
    rightmost, that of verse numbers is in the middle, and that of the text is on the left.
    MAM-with-doc has them the other way round: verse numbers rightmost, doc-notes leftmost.
    """

    part_html: Callable
    link_base: str
    docs_attrs: dict = field(default_factory=dict)
    lemma_attrs: dict = field(default_factory=dict)
    docs_on_right: bool = False


@dataclass
class _DocCtx:
    bkid: str
    hfr_ctx: hfr.HfrCtx
    ver_ndd: VerseNdd
    presentation: DocPresentation | None = None

    def docs_attrs(self):
        return self.presentation.docs_attrs if self.presentation else {}


class _DocType(enum.Enum):
    """Types of documentation for a verse."""

    SELF_CONTAINED = enum.auto()
    A_T_BIDO = enum.auto()
    BIDO = enum.auto()


def html_for_ver_ndd(
    bkid,
    hfr_ctx: hfr.HfrCtx,
    ver_ndd: VerseNdd,
    presentation=None,
    doc_presentation=None,
) -> HtmlForVerse:
    """Return an HtmlForVerse."""
    doc_ctx = _DocCtx(bkid, hfr_ctx, ver_ndd, doc_presentation)
    docs_attrs = doc_ctx.docs_attrs()
    bcvt = ver_ndd.bcvt
    html_for_nondoc = _html_for_nondoc(hfr_ctx, ver_ndd)
    length_of_docs = _length_of_docs_in_doc_veraf(ver_ndd.doc_veraf)
    if not length_of_docs > 400:
        html_for_docs = _html_for_docs(doc_ctx, _DocType.SELF_CONTAINED)
        rows_sc = _rows_for_main_page(
            bcvt, html_for_nondoc, html_for_docs, presentation, doc_presentation
        )
        return HtmlForVerse(rows_sc)  # sc: self-contained (no atb)
    # atb: anchor [with link] to bido
    htd_atb = _html_for_docs(doc_ctx, _DocType.A_T_BIDO)
    htd_bido = _html_for_docs(doc_ctx, _DocType.BIDO)
    rows_atb = _rows_for_main_page(
        bcvt, html_for_nondoc, htd_atb, presentation, doc_presentation
    )
    text_attrs = presentation.text_attrs() if presentation else None
    div_for_bido = _div_for_bido_page(
        bcvt, html_for_nondoc, htd_bido, text_attrs, docs_attrs
    )
    return HtmlForVerse(rows_atb, div_for_bido)


def _rows_for_main_page(
    bcvt,
    html_for_nondoc: vaf.VerseAndFriends,
    html_for_docs: vaf.VerseAndFriends,
    presentation,
    doc_presentation,
):
    rows = [
        _row_for_verse(
            bcvt,
            html_for_nondoc.verse,
            html_for_docs.verse,
            presentation,
            doc_presentation,
        )
    ]
    if html_for_nondoc.vaf_next_cp:
        rows.append(
            _row_for_next_cp(
                html_for_nondoc.vaf_next_cp, html_for_docs.vaf_next_cp, doc_presentation
            )
        )
    if html_for_nondoc.good_ending:
        rows.append(
            _row_for_good_ending(
                html_for_nondoc.good_ending, html_for_docs.good_ending, doc_presentation
            )
        )
    return rows


def _div_for_bido_page(
    bcvt,
    html_for_nondoc: vaf.VerseAndFriends,
    html_for_docs: vaf.VerseAndFriends,
    text_attrs,
    docs_attrs,
):
    """Make a div for cv & doc notes."""
    div_attr = {"style": "max-width: 40em", "lang": "hbo", "dir": "rtl"}
    cv_str = _hebrew_cv_str_verbose(bcvt)
    div_contents_1 = [
        mb_html.para(cv_str),
        mb_html.para(html_for_nondoc.verse, text_attrs),
    ]
    div_contents_2 = []
    if html_for_docs.verse:
        div_contents_2.append(_div_for_docs(html_for_docs.verse, docs_attrs))
    if html_for_docs.vaf_next_cp:
        div_contents_1.append(mb_html.para(html_for_nondoc.vaf_next_cp))
        div_contents_2.append(_div_for_docs(html_for_docs.vaf_next_cp, docs_attrs))
    if html_for_docs.good_ending:
        div_contents_1.append(mb_html.para(html_for_nondoc.good_ending))
        div_contents_2.append(_div_for_docs(html_for_docs.good_ending, docs_attrs))
    div_contents = div_contents_1 + div_contents_2
    return mb_html.div(div_contents, div_attr)


def _div_for_docs(html_for_docs, docs_attrs):
    # A div, since a note with more than one part holds a list, which a p may not hold.
    # It has a p's margins, so that the page looks as it would with a p.
    return mb_html.div(html_for_docs, {"style": "margin-block: 1em", **docs_attrs})


def _datum_for_docs(html_for_docs, docs_attrs):
    if not html_for_docs:
        return mb_html.table_datum(html_for_docs, {})
    return mb_html.table_datum(
        html_for_docs, {"class": "top-n-bot-bordered", **docs_attrs}
    )


def _row(utility, text, html_for_docs, doc_presentation):
    """A row of the table.  utility, the cell with a verse's number or the like, and text are
    pairs of contents and attributes."""
    docs_attrs = doc_presentation.docs_attrs if doc_presentation else {}
    docs_datum = _datum_for_docs(html_for_docs, docs_attrs)
    if doc_presentation and doc_presentation.docs_on_right:
        # The table runs from left to right, but its Hebrew does not.
        cells = [
            mb_html.table_datum(contents, {"dir": "rtl", **(attrs or {})})
            for contents, attrs in (text, utility)
        ]
    else:
        cells = [mb_html.table_datum(*utility), mb_html.table_datum(*text)]
    return mb_html.table_row((*cells, docs_datum))


def _row_for_verse(bcvt, html_for_verse, html_for_docs, presentation, doc_presentation):
    cv_attr = {
        "id": mk_chapnver_id_from_bcvt(bcvt),
        "title": _hebrew_cv_str_verbose_and_wa(bcvt),
        "class": "top-n-bot-bordered end-aligned",
    }
    text_attrs = None
    if presentation:
        cv_attr["title"] += " · " + presentation.tooltip
        cv_attr["class"] += " " + presentation.number_class
        text_attrs = presentation.text_attrs()
    utility = _hebrew_c_or_v_str(bcvt), cv_attr
    text = html_for_verse, text_attrs
    return _row(utility, text, html_for_docs, doc_presentation)


def _row_for_next_cp(html_for_next_cp, html_for_docs, doc_presentation):
    utility = html_for_next_cp, {"class": "top-n-bot-bordered small"}
    return _row(utility, (tuple(), None), html_for_docs, doc_presentation)


def _row_for_good_ending(html_for_good_ending, html_for_docs, doc_presentation):
    utility = "סיום בטוב", {"class": "top-n-bot-bordered small"}
    return _row(utility, (html_for_good_ending, None), html_for_docs, doc_presentation)


def mk_anchor_with_link_to_book(bkid):
    """Return the anchor for a book."""
    return mb_html.anchor_h(bkid, href_for_bkid(bkid))


def mk_anchor_with_link_to_chapter(chnu):
    """Return the anchor for a chapter."""
    cv_id = _mk_chapnver_id(chnu, 1)
    return mb_html.anchor_h(str(chnu), "#" + cv_id)


def _mk_anchor_with_link_to_bido(bkid, cvt, doc_index):
    # quote matters for exactly one book: "E1-Song of Songs" has a space in it.
    href = quote(filename_for_bkid_for_bido(bkid))
    doc_id = _mk_doc_id(cvt, doc_index)
    return mb_html.anchor_h("...", href + "#" + doc_id)


def href_for_bkid(bkid):
    """Return the href of the main file for a book, relative to its directory."""
    # quote matters for exactly one book: "E1-Song of Songs" has a space in it.
    return quote(filename_for_bkid(bkid))


def filename_for_bkid(bkid):
    """Return filename for the main file for a book."""
    osdf = tbn.ordered_short_dash_full_39(bkid)
    return f"{osdf}.html"


def filename_for_bkid_for_bido(bkid):
    """Return filename for the "big doc" file for a book."""
    osdf = tbn.ordered_short_dash_full_39(bkid)
    return f"{osdf}-big-doc.html"


def _html_for_nondoc(hfr_ctx: hfr.HfrCtx, ver_ndd: VerseNdd):
    nondoc_veraf = ver_ndd.nondoc_veraf
    return nondoc_veraf.map_over((hfr.html_for_ren_el, hfr_ctx))


def html_for_self_contained_note(hfr_ctx: hfr.HfrCtx, doc):
    """Return the HTML that a verse's note column has for one note shown in full,
    doc being a note as mam_doc_utils.extract_docs returns it."""
    # A self-contained note uses neither the book nor the verse of its _DocCtx.
    doc_ctx = _DocCtx(None, hfr_ctx, None)
    return _html_for_single_doc_ren_el(doc_ctx, _DocType.SELF_CONTAINED, (0, doc))


def _html_for_docs(doc_ctx: _DocCtx, doc_type):
    # The notes of a verse's three rows are numbered in one sequence, in the order the
    # rows appear, because a note's id is made from the verse and that number alone.
    doc_veraf = doc_ctx.ver_ndd.doc_veraf
    start_of_next_cp = len(doc_veraf.verse)
    start_of_good_ending = start_of_next_cp + len(doc_veraf.vaf_next_cp)
    return vaf.VerseAndFriends(
        _html_for_docs2(doc_ctx, doc_type, 0, doc_veraf.verse),
        _html_for_docs2(doc_ctx, doc_type, start_of_next_cp, doc_veraf.vaf_next_cp),
        _html_for_docs2(doc_ctx, doc_type, start_of_good_ending, doc_veraf.good_ending),
    )


def _html_for_docs2(doc_ctx: _DocCtx, doc_type, start, doc_renels):
    hfd = my_utils.st_map(
        (_html_for_single_doc_ren_el, doc_ctx, doc_type), enumerate(doc_renels, start)
    )
    line_break_seq = (mb_html.line_break(),)
    return _shrink_join(line_break_seq, hfd)


def _mk_chapnver_id(chnu, vrnu):
    """Make a chapter & verse ID like c7v8"""
    return f"c{str(chnu)}v{str(vrnu)}"


def mk_chapnver_id_from_bcvt(bcvt):
    """Make a chapter & verse ID like c7v8"""
    return _mk_chapnver_id(*tbn.bcvt_get_chnu_vrnu(bcvt))


def _mk_doc_id(cvt, doc_index):
    """Make a doc ID like c7v8doc3"""
    return mk_chapnver_id_from_bcvt(cvt) + "doc" + str(1 + doc_index)


def _hebrew_c_or_v_str(bcvt):
    int_chnu, int_vrnu = tbn.bcvt_get_chnu_vrnu(bcvt)
    if int_vrnu == 1:
        # trailing colon allows chapter numbers to be distinguished from verse
        # numbers, for example in doing a search
        return hvn.INT_TO_STR_DIC[int_chnu] + ":"
    return hvn.INT_TO_STR_DIC[int_vrnu]


def _hebrew_cv_str_verbose(bcvt):
    int_chnu, int_vrnu = tbn.bcvt_get_chnu_vrnu(bcvt)
    ch_str = hvn.INT_TO_STR_DIC[int_chnu]
    vr_str = hvn.INT_TO_STR_DIC[int_vrnu]
    return "פרק " + ch_str + " פסוק " + vr_str


def _hebrew_cv_str_verbose_and_wa(bcvt):  # wa: Western Arabic
    int_chnu, int_vrnu = tbn.bcvt_get_chnu_vrnu(bcvt)
    ch_str, vr_str = map(str, (int_chnu, int_vrnu))
    hcsv = _hebrew_cv_str_verbose(bcvt)
    wac = f"{ch_str}:{vr_str}"  # Western Arabic concise
    wacp = f"({wac})"  # Western Arabic concise, [in] parens
    return hcsv + " " + wacp


def _html_for_single_doc_ren_el(doc_ctx: _DocCtx, doc_type, enum_pair):
    doc_index, doc = enum_pair
    lemma_ht = hfr.html_for_ren_el(doc_ctx.hfr_ctx, doc["doc_lemma"])
    lemma = _lemma(doc_ctx, doc_type, doc_index, lemma_ht)
    if doc_type == _DocType.A_T_BIDO:
        anchor_to_bido = _mk_anchor_with_link_to_bido(
            doc_ctx.bkid, doc_ctx.ver_ndd.bcvt, doc_index
        )
        return lemma, " ", anchor_to_bido
    return _bido_or_self_contained(doc_ctx, doc_type, enum_pair, lemma)


def _lemma(doc_ctx: _DocCtx, doc_type, doc_index, lemma_ht):
    span = mb_html.span_c(lemma_ht, "mam-doc-lemma")
    if not (presentation := doc_ctx.presentation):
        return span
    bcvt = doc_ctx.ver_ndd.bcvt
    if doc_type == _DocType.BIDO:
        filename = filename_for_bkid_for_bido(doc_ctx.bkid)
        place = _mk_doc_id(bcvt, doc_index)
    else:
        filename = filename_for_bkid(doc_ctx.bkid)
        place = mk_chapnver_id_from_bcvt(bcvt)
    href = f"{presentation.link_base}{quote(filename)}#{place}"
    return mb_html.anchor(span, {"href": href, **presentation.lemma_attrs})


def _html_for_doc_part(doc_ctx: _DocCtx, doc_part):
    html = hfr.html_for_ren_el(doc_ctx.hfr_ctx, doc_part)
    # The rendered doc-part has true gershayim in the abbreviations of true_gershayim.py's closed
    # list alone, and no geresh but a typed one.  A page has both marks in every abbreviation, and
    # guillemets around every quotation that has typed signs.
    html = typed_marks.in_parts(gershayim.in_parts(html))
    if not (presentation := doc_ctx.presentation):
        return html
    return presentation.part_html(doc_ctx.ver_ndd.bcvt, doc_part, html)


def _bido_or_self_contained(doc_ctx: _DocCtx, doc_type, enum_pair, lemma):
    doc_index, doc = enum_pair
    part0_ht = _html_for_doc_part(doc_ctx, doc["doc_parts"][0])
    part0_attr = {"class": "mam-doc-part-0"}
    if doc_type == _DocType.BIDO:
        part0_attr["id"] = _mk_doc_id(doc_ctx.ver_ndd.bcvt, doc_index)
    else:
        assert doc_type == _DocType.SELF_CONTAINED
    part0 = mb_html.span(part0_ht, part0_attr)
    lemma_sp_part0 = lemma, " ", part0
    parts1c = my_utils.st_map((_html_for_doc_part, doc_ctx), doc["doc_parts"][1:])
    if parts1c:
        uo_list = mb_html.unordered_list(parts1c, {"class": "mam-doc-parts"})
        return *lemma_sp_part0, uo_list
    return lemma_sp_part0


def _length_of_docs_in_doc_veraf(doc_veraf: vaf.VerseAndFriends):
    return (
        _length_of_docs(doc_veraf.verse)
        + _length_of_docs(doc_veraf.vaf_next_cp)
        + _length_of_docs(doc_veraf.good_ending)
    )


def _length_of_docs(docs):
    return sum(map(_length_of_doc, docs), 0)


def _length_of_doc(doc_ren_el):
    return _length_of_renel(doc_ren_el["doc_lemma"]) + _length_of_renel(
        doc_ren_el["doc_parts"]
    )


_DOC_LENGTH = {
    "ren-tag-thin-space": 1,  # 0 would also be reasonable
    "ren-tag-no-break-space": 1,
    "near-aleppo-body-space": 1,
    "mam-kq-k-velo-q-maq": 1,
}


def _length_of_renel(obj):
    if isinstance(obj, (tuple, list)):
        return sum(map(_length_of_renel, obj), 0)
    if renel.obj_is_ren_el(obj):
        if contents := renel.get_ren_el_contents(obj):
            return _length_of_renel(contents)
        return _DOC_LENGTH[renel.get_ren_el_tag(obj)]
    if isinstance(obj, str):
        patt_for_vowacc = r"[\u0590-\u05cf]*"  # vowel or accent
        stripped = re.sub(patt_for_vowacc, "", obj)
        return len(stripped)
    assert False, obj


def _shrink_join(joiner, tup):
    if not tup:
        return tup
    if len(tup) == 1:
        return tup[0]
    return shrink.shrink(tup[0] + joiner + _shrink_join(joiner, tup[1:]))
