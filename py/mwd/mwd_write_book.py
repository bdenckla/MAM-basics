from dataclasses import dataclass, replace

from mb_cmn import bib_locales as tbn
from mb_cmn import my_utils
from mb_cmn import file_io
from mb_cmn import provenance

from mb_misc import mb_html
from mb_misc import my_utils_for_mainish as my_utils_fm
from py_misc import ren_tag_survey as rts
from py_misc import mwd_utils as mwdu
from py_misc import ren_html_for_renel as hfr
from py_misc import ren_html_from_ren_el_mapping as hfrm
from py_misc import mam_doc_utils as doc_utils
from render_wt import render_wikitext as rwt


@dataclass
class _ExtendedWriteCtx:
    bkid: str
    wc_for_main: mb_html.WriteCtx
    wc_for_bido: mb_html.WriteCtx
    hfr_ctx: hfr.HfrCtx
    para_for_chap_ancs: dict


def _pair_of_write_ctxs(ecb, out_paths):
    # near-aleppo: out_paths are the pages' names, which key the pages render_book
    # returns, since the page is rendered in memory and never written here.
    edition, css_hrefs, bkid = ecb
    path_for_main, path_for_bido = out_paths
    title_for_main = f"{edition}: {bkid}"
    title_for_bido = f"{title_for_main}: big docs"
    html_comment = provenance.generated_html_comment(__file__)
    tp_for_main = title_for_main, path_for_main
    tp_for_bido = title_for_bido, path_for_bido
    wr_for_main = mb_html.WriteCtx(
        *tp_for_main,
        css_hrefs=css_hrefs,
        add_wbr=True,
        html_comment=html_comment,
    )
    wr_for_bido = mb_html.WriteCtx(
        *tp_for_bido,
        css_hrefs=css_hrefs,
        add_wbr=True,
        html_comment=html_comment,
    )
    return wr_for_main, wr_for_bido


def _para_for_chap_ancs(bkid, books_mpu):
    """Render chapter anchors (for MAM with doc)"""
    verses = books_mpu[bkid]["verses_plus"]
    bcvts = verses.keys()
    chnus_dic = {tbn.bcvt_get_chnu(bcvt): True for bcvt in bcvts}
    chnus = tuple(chnus_dic.keys())
    anchors = tuple(map(mwdu.mk_anchor_with_link_to_chapter, chnus))
    return mb_html.para(my_utils.intersperse(" ", anchors))


def _extended_write_ctx(ecb, books_mpu, out_paths, ht_tac_for_ren_tag, text_to_html):
    # The mapping selects MAM-with-doc or the near-Aleppo edition's added tags.
    bkid = ecb[2]
    powc = _pair_of_write_ctxs(ecb, out_paths)
    return _ExtendedWriteCtx(
        bkid,
        powc[0],
        powc[1],
        hfr.HfrCtx(ht_tac_for_ren_tag, text_to_html=text_to_html),
        _para_for_chap_ancs(bkid, books_mpu),
    )


def _break_into_chapters(ver_ndds: list[mwdu.VerseNdd]):
    chapters = {}
    for ver_ndd in ver_ndds:
        chnu = tbn.bcvt_get_chnu(ver_ndd.bcvt)
        if chnu not in chapters:
            chapters[chnu] = []
        chapters[chnu].append(ver_ndd)
    return list(chapters.values())


def _html_for_chapter(
    bkid,
    hfr_ctx: hfr.HfrCtx,
    ver_ndds: list[mwdu.VerseNdd],
    verse_presentation=None,
    doc_presentation=None,
):
    hfv_objs = [
        mwdu.html_for_ver_ndd(
            bkid,
            hfr_ctx,
            ver_ndd,
            verse_presentation(ver_ndd.bcvt) if verse_presentation else None,
            doc_presentation,
        )
        for ver_ndd in ver_ndds
    ]
    row_lists_for_main = [hfv.rows_for_main_page for hfv in hfv_objs]
    rows_for_main = my_utils.sum_of_seqs(row_lists_for_main)
    table_for_main = mwdu.mk_table(rows_for_main, doc_presentation)
    chnu = tbn.bcvt_get_chnu(ver_ndds[0].bcvt)
    heading_level_2 = mwdu.mk_chapter_heading_level_2(chnu)
    para_for_mgketer = mwdu.mgketer_dot_org(bkid, chnu)
    div_for_main = mb_html.div(
        (
            heading_level_2,
            table_for_main,
            para_for_mgketer,
        )
    )
    divs_for_bido = [hfv.div_for_bido_page for hfv in hfv_objs if hfv.div_for_bido_page]
    return {"div_for_main": div_for_main, "divs_for_bido": divs_for_bido}


def _html_for_book(
    wrae: _ExtendedWriteCtx, ver_ndds, verse_presentation, doc_presentation
):
    chapters = _break_into_chapters(ver_ndds)
    survey = rts.make()
    hfr_ctx = replace(wrae.hfr_ctx, survey=survey)
    divs_for_main = []
    divs_for_bido = []
    for chapter in chapters:
        chapter = _html_for_chapter(
            wrae.bkid, hfr_ctx, chapter, verse_presentation, doc_presentation
        )
        divs_for_main.append(chapter["div_for_main"])
        divs_for_bido.extend(chapter["divs_for_bido"])
    return {
        "survey": survey,
        "body_for_main": divs_for_main,
        "body_for_bido": divs_for_bido,
    }


def _render_three_col_html(
    wrae: _ExtendedWriteCtx,
    ver_ndds,
    banner,
    banner_for_bido,
    verse_presentation,
    doc_presentation,
):
    """Render 3-column HTML main page and maybe a "big docs" page"""
    # Return pages by path beside the render-tag survey.
    html_for_book = _html_for_book(wrae, ver_ndds, verse_presentation, doc_presentation)
    body_for_main = wrae.para_for_chap_ancs, *html_for_book["body_for_main"]
    if banner is not None:
        body_for_main = (banner, *body_for_main)
    pages = {wrae.wc_for_main.path: mb_html.html_text(body_for_main, wrae.wc_for_main)}
    body_for_bido = html_for_book["body_for_bido"]
    if body_for_bido:
        if banner_for_bido is not None:
            body_for_bido = (banner_for_bido, *body_for_bido)
        pages[wrae.wc_for_bido.path] = mb_html.html_text(
            body_for_bido, wrae.wc_for_bido
        )
    return html_for_book["survey"], pages


def render_book(
    ecb,
    books_mpu,
    out_paths,
    renopts,
    ht_tac_for_ren_tag,
    *,
    text_to_html=None,
    banner=None,
    banner_for_bido=None,
    transform_verse=None,
    verse_presentation=None,
    doc_presentation=None,
):
    """Return the survey and page text for the selected edition, without writes."""
    bkid = ecb[2]
    my_utils_fm.show_progress_g(__file__, "book", bkid)
    io_renlog = {}
    bcvt_to_veraf = rwt.render(bkid, books_mpu, renopts, io_renlog)
    bcvts = tuple(bcvt_to_veraf.keys())
    verafs = (
        [
            replace(veraf, verse=transform_verse(bcvt, veraf.verse))
            for bcvt, veraf in bcvt_to_veraf.items()
        ]
        if transform_verse
        else bcvt_to_veraf.values()
    )
    nondoc = rwt.map_over_verafs(doc_utils.mark_doc_targets, verafs)
    doc = rwt.map_over_verafs(doc_utils.extract_docs, verafs)
    ver_ndd_part_triples = tuple(my_utils.szip(bcvts, nondoc, doc))
    ver_ndds = tuple(mwdu.VerseNdd(*triple) for triple in ver_ndd_part_triples)
    ewc = _extended_write_ctx(
        ecb, books_mpu, out_paths, ht_tac_for_ren_tag, text_to_html
    )
    return _render_three_col_html(
        ewc, ver_ndds, banner, banner_for_bido, verse_presentation, doc_presentation
    )


def write_book(ecb, books_mpu, out_paths):
    """Write MAM-with-doc pages and return their render-tag survey."""
    survey, pages = render_book(
        ecb,
        books_mpu,
        out_paths,
        RENOPTS_MAM_WITH_DOC,
        hfrm.HT_TAC_FOR_RT_FOR_MAM_WITH_DOC,
    )
    for path, page_text in pages.items():
        file_io.with_tmp_openw(path, {}, _write_page_text, page_text)
    return survey


def _write_page_text(page_text, out_fp):
    out_fp.write(page_text)


RENOPTS_MAM_WITH_DOC = {
    "ro_no_slh_word": True,
    "ro_trivial_ketiv_qere_to_doc": True,
    "ro_scrdfftar_to_doc": True,
    # Parameter 2 of מ:דחי and מ:צינור, the chanted word with the accent's stress
    # helper, since Ben asked on 2026-10-26 that MAM-with-doc show those forms;
    # keeping the meteg that parameter 2 lacks in a few calls of מ:דחי, since Ben
    # decided on 2026-10-27 that pages whose font draws a dexi stress helper as a
    # top meteg also show that meteg below the letter.
    "ro_stress_helper": "rv-with-stress-helper-keeping-meteg",
}
