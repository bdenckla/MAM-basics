"""Exports HT_TAC_FOR_RT_FOR_MAM_WITH_DOC & related"""

from typing import Union

from mb_cmn import template_names
from py_misc import near_aleppo_params as nap  # near-aleppo


def _dic_of_c_to_tc(tag, classes):
    return {c: (tag, c) for c in classes}


def font_color_ren_tag(css):
    """The render tag, and HTML class, of a note's text in one of צבע גופן's colors."""
    return f"mam-font-color-{css}"


# One class for each CSS color of template_names.FONT_COLOR_CSS; the MAM-with-doc
# stylesheet, py/mb_misc/styles_mam_with_doc.css, gives each its color.
_HT_SPANS_FOR_FONT_COLORS = [
    font_color_ren_tag(css) for css in template_names.FONT_COLOR_CSS.values()
]


_HT_SPANS_FOR_MAM_WITH_DOC = [
    "mam-doc-target-without-callout",
    "mam-doc-callout",
    #
    "mam-dqq-unstressed",
    "mam-dqq-stressed",
    #
    "mam-kq",
    "mam-kq-k",
    "mam-kq-k-velo-q",
    "mam-kq-k-velo-q-maq",
    "mam-kq-q",
    "mam-kq-q-velo-k",
    #
    "mam-letter-small",
    "mam-letter-large",
    "mam-letter-hung",
    #
    "mam-spi-samekh",
    "mam-spi-pe",
    "mam-spi-invnun",
    #
    "mam-implicit-maqaf",
    "mam-good-ending",
    #
    # The sigil of a quotation in a doc-note: template_names.QUOTED_SIGIL.
    "mam-quoted-sigil",
    # A letter that a doc-note draws attention to: template_names.ATTENTION_LETTER.
    "mam-letter-attention",
]
_HT_BRS_FOR_MAM_WITH_DOC = [
    "mam-br-before-good-ending",
    "mam-br-after-pe",
]
_HT_TAC_FOR_RT_FOR_SPECIAL_SPACES = {
    "ren-tag-octo-space": ("html-tag-octo-space", None),
    "ren-tag-thin-space": ("html-tag-thin-space", None),
    "ren-tag-no-break-space": ("html-tag-no-break-space", None),
}
_HT_SPANS_FOR_SLH_WORD_FOI = [
    "slh-word",
    "mam-letter-small",
    "mam-letter-large",
    "mam-letter-hung",
    "mam-lp-legarmeih",  # why is legarmeh needed?
]
_HT_SPANS_FOR_KETIV_QERE_FOI = [
    "mam-kq",
    "mam-kq-k",
    "mam-kq-q",
    "mam-kq-trivial",
    "mam-kq-q-velo-k",
    "mam-kq-k-velo-q",
    "mam-kq-k-velo-q-maq",
    "mam-doc",
    "mam-dqq-stressed",
    "mam-dqq-unstressed",
    "mam-lp-legarmeih",
    "mam-lp-paseq",
    "slh-word",
    "mam-letter-small",
]
_HT_SPANS_FOR_RARE_TMPLS_FOI = [
    "scrdfftar",
    "sdt-target",
    "sdt-note",
    "slh-word",
    "mam-letter-small",
    "mam-letter-large",
    "mam-spi-pe",
    "mam-br-after-pe",
]
HT_TAC_FOR_RT_FOR_MAM_WITH_DOC: dict[str, tuple[str, Union[str, None]]] = {
    **_HT_TAC_FOR_RT_FOR_SPECIAL_SPACES,
    **_dic_of_c_to_tc("span", _HT_SPANS_FOR_MAM_WITH_DOC),
    **_dic_of_c_to_tc("span", _HT_SPANS_FOR_FONT_COLORS),
    **_dic_of_c_to_tc("br", _HT_BRS_FOR_MAM_WITH_DOC),
    "mam-bold": ("b", None),
    "mam-anchor": ("a", None),
}
# near-aleppo: the near-aleppo edition's mapping, MAM-with-doc's and the tags of the
# clauses it adds to a note, py_misc/near_aleppo_params.py's: a parameter's name, and a
# flag's fixed English sentence, each isolated.
HT_TAC_FOR_RT_FOR_NEAR_ALEPPO_EDITION: dict[str, tuple[str, Union[str, None]]] = {
    **HT_TAC_FOR_RT_FOR_MAM_WITH_DOC,
    nap.LABEL_TAG: ("bdi", nap.LABEL_TAG),
    nap.ENGLISH_TAG: ("bdi", None),
    "near-aleppo-kq-box": ("span", "near-aleppo-kq-box"),
    "near-aleppo-kq": ("ruby", "near-aleppo-kq"),
    "near-aleppo-kq-q": ("rt", None),
    "near-aleppo-kq-rp": ("rp", None),
    "near-aleppo-kq-none": ("span", "near-aleppo-kq-none"),
    "near-aleppo-body-space": ("span", "near-aleppo-body-space"),
}
HT_TAC_FOR_RT_FOR_SLH_WORD_FOI = {
    **_HT_TAC_FOR_RT_FOR_SPECIAL_SPACES,
    **_dic_of_c_to_tc("span", _HT_SPANS_FOR_SLH_WORD_FOI),
}
HT_TAC_FOR_RT_FOR_KETIV_QERE_FOI = {
    **_HT_TAC_FOR_RT_FOR_SPECIAL_SPACES,
    **_dic_of_c_to_tc("span", _HT_SPANS_FOR_KETIV_QERE_FOI),
}
HT_TAC_FOR_RT_FOR_RARE_TMPLS_FOI = {
    **_dic_of_c_to_tc("span", _HT_SPANS_FOR_RARE_TMPLS_FOI),
}
