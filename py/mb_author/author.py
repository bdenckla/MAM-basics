import os

import re
from urllib.parse import quote
from mb_misc import mb_html
from mb_misc import styles_authored
from mb_cmn import file_io
from mb_cmn import provenance
from mb_cmn import str_defs as sd
from mb_cmn.my_utils import sl_map
from mb_cmn.my_utils import sum_of_map
from mb_cmn.my_utils import dv_map
from mb_author import dollar_sub_g


def help_gen_html_file(
    py_file, tdm_ch, fname, title, cbody, body_class=None, viewport=False, finish=None
):
    """Write a page. finish, if given, takes the page's text and returns the text to write."""
    assert_stem_eq(py_file, fname)
    top_dir, css_hrefs = tdm_ch
    if isinstance(css_hrefs, str):
        css_hrefs = (css_hrefs,)
    out_path = f"{top_dir}/{fname}"
    comment = provenance.generated_html_comment(py_file)
    write_ctx = mb_html.WriteCtx(
        title,
        out_path,
        css_hrefs=css_hrefs,
        body_class=body_class,
        html_comment=comment,
        viewport=viewport,
    )
    if finish is None:
        mb_html.write_html_to_file(cbody, write_ctx)
    else:
        page = finish(mb_html.html_text(cbody, write_ctx))
        file_io.with_tmp_openw(out_path, {}, lambda out_fp: out_fp.write(page))
    return fname, title


def dquote(contents):
    """Wrap contents in curly double quotes."""
    if isinstance(contents, str):
        return sd.LDQM + contents + sd.RDQM
    if mb_html.is_htel(contents):
        return [sd.LDQM, contents, sd.RDQM]
    return [sd.LDQM, *contents, sd.RDQM]


def paren(inner):
    return ["(", inner, ")"]


def std_anchor(anchor_proper, quoted_part):
    return [anchor_proper, ", “", quoted_part, ".”"]


def book_title(contents):
    return mb_html.span_c(dollar_sub(contents), "book-title")


def span_gray(contents):
    return mb_html.span_c(dollar_sub(contents), "gray")


def emphasis(contents):
    return mb_html.emphasis(dollar_sub(contents))


def table_datum(contents):
    return mb_html.table_datum(dollar_sub(contents))


def stem_eq(path1, path2):
    py_stem = _norm_stem(path1)
    out_stem = _norm_stem(path2)
    if out_stem == "index":
        return py_stem.endswith("index") and py_stem != "index"
    return py_stem == out_stem


def assert_stem_eq(path1, path2):
    assert stem_eq(path1, path2), (path1, path2)


def para(contents, attr=None):
    return mb_html.para(dollar_sub(contents), attr)


def para_cc(contents, attr=None):
    """para with class=center"""
    return para(contents, {"class": "center"})


def para_dr_cc(contents, attr=None):
    """para with dir=rtl, class=center"""
    return para(contents, {"dir": "rtl", "class": "center"})


def blockquote(contents, attr=None):
    return mb_html.blockquote(dollar_sub(contents), attr)


def unordered_list(items, attr=None):
    """Create an unordered list with dollar_sub applied to each item"""
    return mb_html.unordered_list([dollar_sub(item) for item in items], attr)


def ordered_list(items, attr=None):
    """Create an ordered list with dollar_sub applied to each item"""
    return mb_html.ordered_list([dollar_sub(item) for item in items], attr)


def heading_level_1(contents, attr=None):
    """Create a level 1 heading with dollar_sub applied to the contents"""
    return mb_html.heading_level_1(dollar_sub(contents), attr)


def heading_level_2(contents, attr=None):
    """Create a level 2 heading with dollar_sub applied to the contents"""
    return mb_html.heading_level_2(dollar_sub(contents), attr)


def heading_level_3(contents, attr=None):
    """Create a level 3 heading with dollar_sub applied to the contents"""
    return mb_html.heading_level_3(dollar_sub(contents), attr)


def hbo(contents, attr=None, *, lifted=False):
    """Pointed Hebrew, in the pointed-Hebrew font.

    That is lang="hbo", which the stylesheets set in Taamey D at 140% so that
    points and accents are legible. Hebrew with no point or accent keeps the
    surrounding font instead, so this raises on it: give it to unpointed. Ben
    has asked for that on 2026-07-28, 2026-10-26 and 2026-11-08; the hebrew-prose
    skill's references/rendered-prose.md, "Unpointed Hebrew keeps the surrounding
    font", gives his words.

    The one exception is a form lifted whole from a text or an edition and set
    beside the forms it is compared with, which keeps their font, pointed or
    not: pass lifted=True for it (Ben, 2026-10-26, of the MAM-for-Sefaria
    examples: "keep those in one font (namely the font for pointed hebreW)").
    """
    if not lifted and is_unpointed_hebrew(contents):
        raise ValueError(
            "unpointed Hebrew in the pointed-Hebrew font:"
            f" {_text_of(contents)!r}; use author.unpointed"
        )
    return mb_html.bdi(contents, _awl(attr, "hbo"))


def unpointed(contents, attr=None):
    """Unpointed Hebrew: isolated for its direction, in the surrounding font.

    A <bdi> without lang, as mam4sef_common.unpointed renders it; see hbo for
    why. Raises on Hebrew with a point or an accent, which belongs in hbo.
    """
    if _HEBREW_MARK_RE.search(_text_of(contents)):
        raise ValueError(
            f"pointed Hebrew given to author.unpointed: {_text_of(contents)!r}"
        )
    return mb_html.bdi(contents, attr)


def unpointed_with_ellipsis_title(
    abbrev_with_ellipsis: str, full_label: str, attr=None
):
    """An abbreviated unpointed Hebrew label, its ellipsis dotted-underlined.

    The full label is the title, shown on hover. Its callers abbreviate template
    names, which are unpointed, so it is unpointed's; it was
    hbo_with_ellipsis_title until 2026-11-08.
    """
    assert abbrev_with_ellipsis.count("...") == 1, abbrev_with_ellipsis
    prefix, suffix = abbrev_with_ellipsis.split("...")
    attr_nn = attr or {}
    assert "title" not in attr_nn, attr_nn
    attr_with_title = {"title": full_label, **attr_nn}
    return unpointed(
        [
            prefix,
            mb_html.span("...", {"class": "ellipsis-title"}),
            suffix,
        ],
        attr_with_title,
    )


def para_hbo(contents, attr=None):
    return mb_html.para(contents, _awc(_awl(attr, "hbo"), "center"))


def para_hbo_es(contents, attr=None):
    class_val = "center extra-letter-spacing"
    return mb_html.para(contents, _awc(_awl(attr, "hbo"), class_val))


def para_modhe(contents, attr=None):
    """Modern Hebrew"""
    return mb_html.para(contents, _awl(attr, "he"))


def hbo_big(contents, attr=None):
    return hbo(contents, _awc(attr, "big"))


def hbo_es(contents, attr=None):
    return hbo(contents, _awc(attr, "extra-letter-spacing"))


def hbo_big_es(contents, attr=None):
    return hbo(contents, _awc(attr, "big extra-letter-spacing"))


def para_for_img(img_path, widthclass=None, width_em=None):
    """An image on its own centered line.

    widthclass picks one of the stylesheet's fixed width classes. width_em
    instead states this image's own width, which is what an import from a
    source with its own page geometry needs: document.css caps width
    at 100% but never sets it, so without this an image renders at whatever
    intrinsic size it happens to have been downloaded at.
    """
    assert not (widthclass and width_em), (img_path, widthclass, width_em)
    img_class = {"class": widthclass} if widthclass is not None else {}
    img_style = {"style": f"width: {width_em}em"} if width_em is not None else {}
    # The image files' names have spaces, which a URL may not hold as they are.
    src = quote(f"img/{img_path}", safe="/")
    img_element = mb_html.img({"src": src, **img_class, **img_style})
    return mb_html.para(img_element, {"class": "center"})


def table_c(contents, attr=None):
    """Create a centered table"""
    return mb_html.table(contents, _awc(attr, "center"))


def para_ul(para_contents, ul_items):
    return [
        para(para_contents),
        unordered_list(ul_items),
    ]


def para_ol(para_contents, ol_items):
    return [
        para(para_contents),
        ordered_list(ol_items),
    ]


def para_table(cpara_before, table_data, cparas_after=None):
    return [
        para(cpara_before),
        std_table(table_data),
        *sl_map(para, cparas_after or []),
    ]


def he_en_gen_html_file(
    py_file, tdm_ch, fname, title, cbody, body_class=None, finish=None
):
    """Write a page of he_en_table_wct tables, a section of the Introduction to MAM in
    Hebrew and English side by side, with a control that shows Hebrew, English or both,
    by Ben's Decision 2A of doc/PLAN-english-intro.md.

    The control and its script, styles_authored.HE_EN_VIEW_JS, open the body, so that the
    script chooses the view before the tables are parsed. py/main_authored.py copies the
    script beside the page, as it does the page's style.css, whose rules the views are.
    The page asks for the viewport tag, so that a phone stacks the two sides rather than
    shrinking the desktop layout. finish is help_gen_html_file's.
    """
    return help_gen_html_file(
        py_file,
        tdm_ch,
        fname,
        title,
        [*_he_en_view_control(), *cbody],
        body_class,
        viewport=True,
        finish=finish,
    )


def he_en_table_wct(ti_he_en_triples, row_ids=None):
    """Hebrew-English table with centered titles, for a page that he_en_gen_html_file
    writes.

    Each triple is a section's English label, or None, its Hebrew cell and its English
    cell. The Hebrew is on the left. The classes are what the page's view control shows
    and hides: he-side for the Hebrew cells, en-side for the English cells and the label
    rows, which only the English has. row_ids, if given, has each triple's id for links to
    its row, or None: a link cannot lead to a cell that the view hides.
    """
    ids = row_ids or [None] * len(ti_he_en_triples)
    cg = mb_html.colgroup(
        [mb_html.col({"width": "40%"}), mb_html.col({"width": "60%"})]
    )
    pairs = zip(ti_he_en_triples, ids, strict=True)
    args_to_table = [
        cg,
        *(r for t, i in pairs for r in _he_en_table_wci_row_pair(t, i)),
    ]
    return mb_html.table(args_to_table, {"class": "center he-en"})


def he_en_english_only(contents):
    """Matter of a he_en_gen_html_file page, outside its tables, that only the English
    has, which the view control hides with the English cells."""
    return mb_html.div(contents, {"class": "en-side"})


def he_en_footnote_ref(n, text, side):
    """The reference to footnote n in one side's cells of a he_en_gen_html_file page.

    side is "he" or "en". Each side has ids of its own, so that a reference in an English
    cell leads to the English copy of the note, whose mark (he_en_footnote_mark) leads
    back to it, and a reference in a Hebrew cell to the Hebrew copy. The ids are unique on
    a page that refers to each note once on each side.
    """
    _check_he_en_side(side)
    return mb_html.anchor(text, {"id": f"fnref-{side}-{n}", "href": f"#fn-{side}-{n}"})


def he_en_footnote_mark(n, text, side):
    """The mark that opens one side's copy of footnote n, linking back to the reference
    on that side (he_en_footnote_ref)."""
    _check_he_en_side(side)
    return mb_html.anchor(text, {"id": f"fn-{side}-{n}", "href": f"#fnref-{side}-{n}"})


def dollar_sub(contents):
    return dollar_sub_g.dollar_sub_g(_DOLLAR_SUB_DISPATCH, contents)


def std_table(
    table_data,
    coldirs=None,
    tdattrs=None,
    arg_to_troh=None,
    thattrs=None,
):
    if coldirs:
        assert not tdattrs
        tdattrs = [{"dir": coldir} for coldir in coldirs]
    args_to_table = sl_map((_std_row_of_data, tdattrs), _de_dict(table_data))
    if arg_to_troh:
        header_row = _std_row_of_headers(arg_to_troh, thattrs)
        args_to_table = [header_row, *args_to_table]
    return table_c(args_to_table)


def anchor_h(contents, href_val):
    return mb_html.anchor_h(dollar_sub(contents), href_val)


def anc_h(contents, href_val):
    return anchor_h(contents, href_val)


def span_color(contents, color):
    """Colored text. Like every other wrapper here, dollar-substituted.

    It was the one exception, which meant a "$Galgal" handed to it reached
    the reader as the literal characters "$Galgal".
    """
    return mb_html.span(dollar_sub(contents), {"style": f"color: {color}"})


# def pasoleg_pas(string: str):
#     return _pasoleg_xxx(string, "$sub_pe")


# def pasoleg_leg(string: str):
#     return _pasoleg_xxx(string, "$sub_lamed")


# def pasoleg_qm(string: str):
#     return _pasoleg_xxx(string, "$sub_qm")


# def note_on_arabizi_3():
#     return [
#         ["(Above I use “3” for the Hebrew letter $ayin,"],
#         [" following the convention of Arabizi, the Arabic chat alphabet."],
#         [" So, for example, געיה is transliterated as"],
#         [" $gaya rather than more conventional"],
#         [" alternatives such as $gaya_with_half_ring_for_ayin.)"],
#     ]


#############################################################################
#############################################################################


def _he_en_table_wci_row_pair(ti_he_en_triple, row_id):
    """A section's label row, if it has a label, and its row of Hebrew and English. The
    cells' top alignment and the label's centering are style.css's (td.he-side,
    td.en-side and tr.he-en-label), so that the views can change them."""
    title, hebrew, english = ti_he_en_triple
    cells = [
        mb_html.table_datum(_std_cell(hebrew), {"class": "he-side", "dir": "rtl"}),
        mb_html.table_datum(_std_cell(english), {"class": "en-side", "dir": "ltr"}),
    ]
    content_row = mb_html.table_row(cells, {"id": row_id} if row_id else None)
    if title is None:
        return [content_row]
    title_cell = mb_html.table_datum(_std_cell(para_cc(title)), {"colspan": "2"})
    title_row = mb_html.table_row([title_cell], {"class": "he-en-label en-side"})
    return [title_row, content_row]


def _check_he_en_side(side):
    if side not in ("he", "en"):
        raise ValueError(f"not a side of a he_en_table_wct table: {side!r}")


def _he_en_view_control():
    """The view control of a he_en_gen_html_file page, and the script that runs it.

    The buttons are labeled with Hebrew's own name for Hebrew (_HE_EN_VIEW_HEBREW),
    "English" and "Both". The control is hidden until the script shows it. A page whose
    script does not run shows both sides, which is the button marked pressed here.
    """
    buttons = [
        _he_en_view_button(_HE_EN_VIEW_HEBREW, "he", {"lang": "he", "dir": "rtl"}),
        _he_en_view_button("English", "en", {"lang": "en"}),
        _he_en_view_button("Both", "both", {"lang": "en"}),
    ]
    control_attr = {
        "id": "he-en-view",
        "class": "he-en-view",
        "role": "group",
        "aria-label": "Languages shown",
        "hidden": "",
    }
    script = mb_html.script(None, {"src": styles_authored.HE_EN_VIEW_JS})
    return [mb_html.div(buttons, control_attr), script]


def _he_en_view_button(label, view, lang_attr):
    pressed = "true" if view == "both" else "false"
    attr = {"type": "button", "data-view": view, "aria-pressed": pressed, **lang_attr}
    return mb_html.button(label, attr)


def _de_dict(table_data):
    if isinstance(table_data, dict):
        return [[k, *v] for k, v in table_data.items()]
    return table_data


def _std_row_of_data(tdattrs, cells):
    return mb_html.table_row_of_data(sl_map(_std_cell, cells), tdattrs)


def _std_row_of_headers(cells, thattrs=None):
    if thattrs is None:
        return mb_html.table_row_of_headers(sl_map(_std_cell, cells))
    ths = [mb_html.table_header(_std_cell(c), a) for c, a in zip(cells, thattrs)]
    return mb_html.table_row(ths)


def _std_cell(htel):
    """A cell of std_table. An all-Hebrew string cell is isolated for its
    direction, and in the pointed-Hebrew font only if it is pointed."""
    if isinstance(htel, str):
        if re.search(r"[א-ת]", htel) and not re.search(r"[A-Za-z]", htel):
            return unpointed(htel) if is_unpointed_hebrew(htel) else hbo(htel)
    return dollar_sub(htel)


def _text_of(contents):
    """The text of contents, through any elements nested in it."""
    if isinstance(contents, str):
        return contents
    if isinstance(contents, (list, tuple)):
        return "".join(_text_of(item) for item in contents)
    if mb_html.is_htel(contents):
        return _text_of(contents.get("contents") or [])
    return ""


def is_unpointed_hebrew(contents):
    """Whether contents has a Hebrew letter and no point or accent.

    Public for the pages that write their own lang="hbo" markup, so that they
    apply hbo's rule with the same test."""
    text = _text_of(contents)
    return bool(_HEBREW_LETTER_RE.search(text)) and not _HEBREW_MARK_RE.search(text)


def romanized_text(key: str):
    """The transliteration that a placeholder such as "$dagesh" stands for, or None where
    this module has no placeholder of that name or the placeholder is not a transliteration.

    Public for mam_intro/terms.py, whose hovers have the spelling that the authored pages
    have in their text."""
    value = _DOLLAR_SUB_DISPATCH.get(key)
    if mb_html.is_htel(value) and value.get("attr") == {"class": "romanized"}:
        return _text_of(value)
    return None


def _romanized(string: str):
    assert isinstance(string, str)
    return mb_html.span_c(string, "romanized")


def _cap(string: str):
    words = string.split(" ")
    return " ".join(word.capitalize() for word in words)


def _abbreviation_sc(string: str, cap=False):
    return _small_caps(string, cap)


def _unicode_name_sc(string: str):
    return _small_caps(string)


def _small_caps(string: str, cap=False):
    if cap:
        # Leave in normal caps (e.g. "BHS") rather than messing around with
        # first letter (e.g. "B") in normal caps followed by rest (e.g. "HS")
        # in small caps.
        return string
    return mb_html.abbr(string, {"class": "small-caps"})


def _awc(attr, class_val):
    """attributes with class"""
    return _add_attr(attr, "class", class_val)


def _awl(attr, lang_val):
    """attributes with lang"""
    return _add_attr(attr, "lang", lang_val)


def _add_attr(attrdic, attrkey, attrval):
    """add key and value to attributes dictionary"""
    attrdic_nn = attrdic or {}  # nn: non-None
    assert attrkey not in attrdic_nn
    return {attrkey: attrval, **attrdic_nn}


def _rom_with_cap(locase_key: str, locase_val: str):
    out = {
        locase_key: _romanized(locase_val),
        _upcase_key(locase_key): _romanized(_cap(locase_val)),
    }
    if _is_multiword_romanized(locase_val):
        out[_icap_key(locase_key)] = _romanized(_initial_cap(locase_val))
    return out


# def _rom_with_wpl(locase_key: str, letter_name: str, letter_itself: str):
#     """wpl: with parenthesized letter"""
#     return {
#         locase_key: _rom(letter_name),
#         _wpl_key(locase_key): [_rom(letter_name), f" ({letter_itself})"],
#     }


def _upcase_key(locase_key: str):
    key = locase_key
    assert key.startswith("$")
    assert len(key) > 1
    assert key[1].isalpha()
    assert key[1].islower()
    return "$" + key[1].upper() + key[2:]


def _icap_key(locase_key: str):
    upcased = _upcase_key(locase_key)
    return "$icap_" + upcased[1:]


def _initial_cap(string: str):
    assert string
    return string[0].upper() + string[1:]


def _is_multiword_romanized(string: str):
    return " " in string or "/" in string


# def _wpl_key(key: str):
#     """wpl: with parenthesized letter"""
#     return f"{key}_wpl"


def _stem(path):
    basename = os.path.basename(path)
    return os.path.splitext(basename)[0]


def _norm_stem(path):
    return _stem(path).replace("-", "_")


def _anc_h(contents, href_val):
    return mb_html.anchor_h(contents, href_val)


# A point or an accent: what makes Hebrew pointed, as
# accgram.almost_errors_html_shared._HEBREW_MARK_RE has it. Maqaf, paseq and
# sof pasuq are punctuation, not pointing. Escapes, because a bare combining
# mark in a literal floats on its quote; U+05C8 and U+05C9, Phonetic MAM's
# annotation marks, have no Unicode names.
_HEBREW_MARK_RE = re.compile(
    "[\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW POINT METEG}"
    "\N{HEBREW POINT RAFE}"
    "\N{HEBREW POINT SHIN DOT}\N{HEBREW POINT SIN DOT}"
    "\N{HEBREW MARK UPPER DOT}\N{HEBREW MARK LOWER DOT}"
    "\N{HEBREW POINT QAMATS QATAN}-\U000005c9]"
)
_HEBREW_LETTER_RE = re.compile("[א-ת]")

# Hebrew's own name for Hebrew, the label of the view control's button for the Hebrew
# alone. It is the label that the Hebrew introduction's root page gives its link to the
# Hebrew abstract, beside "English" for the English one (in/mam-ws-intro/root.mediawiki),
# and was copied from there by script.
_HE_EN_VIEW_HEBREW = "עברית"

_AID = "https://www.chabad.org/library/bible_cdo/aid"
_G = "https://docs.google.com/document/u/0"
_URL_PROPOSAL_ALT_YBY = f"{_G}/d/1M7-sVTuKEJLdFRDXLpOeKEjtynSTvY2EM6Lj1uK4ylA/edit"
_URL_PROPOSAL_ZARQA = f"{_G}/d/1qJby64wXq9ueTUHXFlIlYdgohRFlnUqT4SkyNEFWMKU/edit"
_URL_CTR_CDROM_NLI = "https://www.nli.org.il/en/items/NNL_ALEPH990019164710205171/NLI"
_URL_CHABAD = "https://www.chabad.org/"
_URL_CHABAD_TANAKH = f"{_AID}/63255/jewish/The-Bible-with-Rashi.htm"
_URL_CHABAD_PSALM_32 = f"{_AID}/16253/#lt=he"
_URL_JUD_PRESS_NAKH = (
    "https://judaicapress.com/collections/torah-study/products"
    "/judaica-press-prophets-and-writings-24-vol-set"
)
_ANCHORS = {
    "$anc_proposal_alt_yby": _anc_h("proposal", _URL_PROPOSAL_ALT_YBY),
    "$anc_proposal_zarqa": _anc_h("proposal", _URL_PROPOSAL_ZARQA),
    "$anc_record_ctr_cdrom_nli": _anc_h("record", _URL_CTR_CDROM_NLI),
    "$anc_Chabad_website": _anc_h("Chabad website", _URL_CHABAD),
    "$anc_Chabad_CTR": _anc_h("The Complete Tanach with Rashi", _URL_CHABAD_TANAKH),
    "$anc_Chabad_Psalm_32": _anc_h("Psalm 32", _URL_CHABAD_PSALM_32),
    "$anc_Jud_Press_Nakh": _anc_h("Prophets and Writings", _URL_JUD_PRESS_NAKH),
}
_UNICODE_NAME_SC = {
    # Spelled out, in the long form of "$HOLAM_HASER_FOR_VAV" below, so that
    # the short "$AH" is free to be the abbreviation "AH" that Part 4 of the
    # urwotm series uses throughout its own prose.
    "$ATNAH_HAFUKH": "ATNAH HAFUKH",
    "$GERESH": "GERESH",
    "$GERMUQ": "GERESH MUQDAM",
    "$HHFV": "HOLAM HASER FOR VAV",
    "$HOLAM": "HOLAM",
    "$TIPEHA": "TIPEHA",
    "$TSERE": "TSERE",
    "$HIRIQ": "HIRIQ",
    "$TSINOR": "TSINOR",
    "$YETIV": "YETIV",
    "$QAMATS": "QAMATS",
    "$QQ": "QAMATS QATAN",
    "$ZARQA": "ZARQA",
    "$ZINOR": "ZINOR",
    "$ZWJ": "ZWJ",
    "$HOLAM_HASER_FOR_VAV": "HOLAM HASER FOR VAV",
    "$MAHAPAKH": "MAHAPAKH",
    "$POINT_SEGOL": "POINT SEGOL",
    "$DEHI": "DEHI",
}
_ABBR_SC = {
    "$CD_ROM": "CD-ROM",
    "$BHS": "BHS",
    # The urwotm series names these beside $BHS constantly, and a small-caps
    # "BHS" next to a full-size "WLC" in the same sentence reads as an error.
    "$WLC": "WLC",
    "$UXLC": "UXLC",
    "$BHQ": "BHQ",
    "$JPS": "JPS",
    # Part 4's own abbreviation for atnax hafukh. Distinct from "$ah", the
    # romanized full name, and from "$ATNAH_HAFUKH", the Unicode name.
    "$AH": "AH",
    "$CTR": "CTR",
    "$CTR_A": "CTR-A",
    "$CTR_B": "CTR-B",
    "$IVS": "IVS",
    "$MAM": "MAM",
    "$JP": "JP",
    "$JP_A": "JP-A",
    "$JP_B": "JP-B",
    "$NLI": "NLI",
    "$SEWG": "SEWG",
    "$KCT": "KCT",
    "$SBB": "SBB",
    "$WMG": "WMG",
    "$MG": "MG",
    "$TM": "TM",
    "$JC": "JC",
    "$FS": "FS",
    "$AC": "AC",
    "$LC": "LC",
    "$LSSLG": "LSSLG",
}
_ROMANIZED = {
    "$aliyah": "aliyah",
    # Ben's page-specific exception in notes_on_aliyot; the ordinary aliyot
    # placeholder below retains an English noun for other authored prose.
    "$technical_aliyot": "aliyot",
    "$kohen": "kohen",
    "$levi": "levi",
    "$yisrael": "yisrael",
    "$maftir": "maftir",
    "$alef": "alef",
    "$tsere": "tsere",
    "$gaya_with_half_ring_for_ayin": "gaʿya",
    "$germuq": "geresh muqdam",
    "$meteg": "meteg",
    # The two readings of U+05BD together, for prose that means the mark
    # rather than either reading of it. Silluq has no key of its own: it is
    # meteg's verse-final reading, never a mark you can name from a codepoint.
    "$meteg_sl_silluq": "meteg/silluq",
    "$rafeh": "rafeh",
    "$xumash": "ḥumash",
    "$masorah": "masorah",
    "$masorah_qetanah": "masorah qetannah",
    "$masorah_gedolah": "masorah gedolah",
    "$ketiv_velo_qere": "ketiv velo qere",
    "$qere_velo_ketiv": "qere velo ketiv",
    "$ketiv_veqere": "ketiv veqere",
    "$naqdan": "naqdan",
    "$tsade": "tsade",
    "$bet": "bet",
    "$vet": "vet",
    "$dalet": "dalet",
    "$dagesh": "dagesh",
    "$dagesh_xazaq": "dagesh ḥazaq",
    "$taxton": "taḥton",
    "$elyon": "ʿelyon",
    "$samekh": "samekh",
    "$sof_pasuq": "sof pasuq",
    "$atnax": "atnaḥ",
    "$ben_yomo": "ben yomo",
    "$pazer_gadol": "pazer gadol",
    "$qarney_parah": "qarney parah",
    "$germuq_gm": "g. m.",
    "$mahapakh_metsunneret": "mahapakh metsunneret",
    "$mem": "mem",
    "$merkha": "merkha",
    "$merkha_metsunneret": "merkha metsunneret",
    "$oleh_veyored": "oleh veyored",
    "$revia": "revia",
    "$shalshelet": "shalshelet",
    "$shalshelet_gedolah": "shalshelet gedolah",
    "$shalshelet_qetanah": "shalshelet qetannah",
    "$revmug": "revia mugrash",
    "$telisha": "telisha",
    "$telisha_gedolah": "telisha gedolah",
    "$tevir": "tevir",
    "$vav": "vav",
    "$qq": "qamats qatan",
    "$qg": "qamats gadol",
    "$qamats_yod": "qamats-yod",
    "$zarqa": "zarqa",
    "$tarxa": "tarḥa",
    "$geresh": "geresh",
    "$gershayim": "gershayim",
    "$tav": "tav",
    "$tav_rafeh": "tav rafeh",
    "$segol": "segol",
    "$hehe": "he",  # hehe = Hebrew [letter] he (avoids clash with English "he")
    "$tipexa": "tipeḥa",
    "$xet": "ḥet",
    "$xolam": "ḥolam",
    "$xolam_xaser_xx": "ḥ. ḥ.",  # a bit like germuq_gm
    "$malei": "malei",
    "$xiriq": "ḥiriq",
    "$xiriq_qatan": "ḥiriq qatan",
    "$kaf": "kaf",
    "$kaf_rafeh": "kaf rafeh",
    "$khaf": "khaf",
    "$pasoleg": "paseq/legarmeh",
    "$azla": "azla",
    "$legarmeh_leg": "leg.",
    "$yod": "yod",
    "$shin": "shin",
    "$sin": "sin",
    "$pe": "pe",
    "$resh": "resh",
    "$lamed": "lamed",
    "$patax": "pataḥ",
    "$shuruq": "shuruq",
    "$xataf": "ḥataf",
    "$xataf_shewa": "ḥataf shewa",
    "$xataf_patax": "ḥataf pataḥ",
    "$xataf_segol": "ḥataf segol",
    "$nun": "nun",
    "$pashta": "pashta",
    "$xolam_malei": "ḥolam malei",
    "$illuy": "illuy",
}
_UNICODE_NAME_SC = dv_map(_unicode_name_sc, _UNICODE_NAME_SC)
_ABBR_SC = dv_map(_abbreviation_sc, _ABBR_SC)
_ROMANIZED = dv_map(_romanized, _ROMANIZED)
_DOLLAR_SUB_DISPATCH = {
    #
    # "$sub_qm": mb_html.sub("?"),
    # "$sub_pe": mb_html.sub("פ"),
    # "$sub_lamed": mb_html.sub("ל"),
    #
    "$thinsp": sd.THSP,
    "$hairsp": sd.HAIRSP,
    "$hs_sl_hs": f"{sd.HAIRSP}/{sd.HAIRSP}",
    "$almost_equal_to": "\N{ALMOST EQUAL TO}",  # ≈
    #
    "$gaya": "געיה",
    "$parashah_sl_aliyah": _romanized("parashah/aliyah"),
    "$YBY": mb_html.abbr(
        "YBY", {"class": "small-caps", "title": "Unicode YERAH BEN YOMO"}
    ),
    #
    **_rom_with_cap("$ayin", "ayin"),
    **_rom_with_cap("$oleh", "oleh"),
    **_rom_with_cap("$shewa", "shewa"),
    **_rom_with_cap("$tsinnorit", "tsinnorit"),
    **_rom_with_cap("$xolam_xaser", "ḥolam ḥaser"),
    **_rom_with_cap("$yored", "yored"),
    **_rom_with_cap("$yetiv", "yetiv"),
    **_rom_with_cap("$darga", "darga"),
    **_rom_with_cap("$mahapakh", "mahapakh"),
    **_rom_with_cap("$munax", "munaḥ"),
    **_rom_with_cap("$munleg", "munaḥ legarmeh"),
    **_rom_with_cap("$pazer", "pazer"),
    **_rom_with_cap("$legarmeh", "legarmeh"),
    # Moved here from _ROMANIZED for the cap key: the ArtScroll review opens a
    # bullet with "Maqaf appears in neither ...".
    **_rom_with_cap("$maqaf", "maqaf"),
    **_rom_with_cap("$paseq", "paseq"),
    **_rom_with_cap("$tsinnor", "tsinnor"),
    **_rom_with_cap("$qamats", "qamats"),
    **_rom_with_cap("$dexi", "deḥi"),
    #
    **_ANCHORS,
    **_UNICODE_NAME_SC,
    **_ABBR_SC,
    **_rom_with_cap("$ketiv", "ketiv"),
    **_rom_with_cap("$qere", "qere"),
    **_rom_with_cap("$ketiv_qere", "ketiv/qere"),
    **_rom_with_cap("$parashah", "parashah"),
    **_rom_with_cap("$petuxah", "petuḥah"),
    **_rom_with_cap("$setumah", "setumah"),
    # Moved here from _ROMANIZED for the cap key: Part 1 opens a sentence
    # with "Qadma is still an error".
    **_rom_with_cap("$qadma", "qadma"),
    # "$icap_Ah" is the one Part 4 wants where a sentence opens with
    # "Atnax hafukh"; "$Ah" capitalizes both words.
    **_rom_with_cap("$ah", "atnaḥ hafukh"),
    **_rom_with_cap("$galfukh", "galfukh"),
    **_rom_with_cap("$galgal", "galgal"),
    **_rom_with_cap("$yby", "yeraḥ ben yomo"),
    **_ROMANIZED,
    # Keep established placeholder keys and their chosen prose conventions.
    "$aliyot": (_romanized("aliyah"), " portions"),
    "$parashiyot": _romanized("parashot"),
}


# אבגדה וזחטי כלמנס עפצקר שת
# Our code plus a highlight of unintuitive choices:
# ABGDH VZXEY KLMNO 3PCQR JF plus ISTUW unused
#         XE      O 3 C   JF
# X: ח
# E: ט
# O: ס (the letter O not the digit 0)
# 3: ע (Arabizi)
# C: צ (Michigan-Claremont)
# J: ש (vs O for ס, leaving S unused)
# F: ת (vs E for ט, leaving T unused)
#
# Pairs of note: E/F for ט/ת; O/J for ס/ש (leaving T and S unused).
# I.e. EF for tet/tav, OJ for samekh/shin.
#
# Michigan-Claremont plus where I differ from it:
# )BGDH WZX+Y KLMNS (PCQR $T plus ampersand (&) for sin
# A     V  E      O 3     JF
# (To stay alphanumeric, I use AE3J for אטעש instead of ")+($".)
# (My plain differences are VOF for וסת instead of "WST".)
#
# Another code of ours plus where this one differs (ignoring case):
# αbgdh vzxθy klmnσ 3pcqr $τ
# A        E      O       JF
# Pairs of note: θ/τ for ט/ת; σ/$ for ס/ש (leaving t and s unused).
# I.e. theta/tau for tet/tav, sigma/dollar-sign for samekh/shin.
# (To stay alphanumeric, I use AEOJF for אטסשת instead of "αθσ$τ".)
#
# For another approach, Google SimHebrew (Jonathan Orr-Stav).
