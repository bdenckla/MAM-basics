"""Exports gen_html_file, which writes gh-pages/textual-variants-review/index.html.

Ported from the Google Doc 'Review of "Textual Variants … B19a …"', Ben's review of an
article by Edson de Faria Francisco. Its published copy is
https://docs.google.com/document/d/e/2PACX-1vSD53ZHZQOOu9oppVN3k19zdaOPhvR97tCFdJT1q9WJXze1gzAMfPeAbQao-k2EYgzOK2MtyLweOn5h/pub
and the document itself is
https://docs.google.com/document/d/1arLD39IEJwpfbftTMc3yExTdutDIhy6tBmha3ydFLIg/edit
A throwaway converter generated this module from the document's zip export of
2026-12-28, so no prose and no Hebrew was retyped. The export's words agreed with the
published copy's word for word, except that the published copy still had a first line,
"Ben Denckla", that the document no longer has.

THE WORDS ARE THE DOCUMENT'S, except where Ben's decisions 80-1 to 80-4 of the same day
changed them. The document has none of these changes:

* fourteen slips are corrected: four in the section on Paratext's Tanakh, three in
  §1 c2, three in §2 c7, one each in §5 c22 and the Conclusion, and the Hebrew of the
  headings of §3 c15 and §4 c18.
* in §3 c14, the erasure turns a bet into a kaf, where the document has the two letters
  the other way round.
* the names of vowels, letters and signs have the site's spellings: ḥataf, male, maqaf,
  shuruq and vav. The names in quotations from the article keep the article's spellings.
  So does the phrase in §5 c22 that spells out what the article means by "shûreq": the
  article, too, writes "the letter waw".

THE HEADINGS ARE A LEVEL LOWER. The document's title is the h1, so its headings of the
first and second level are h2 and h3.

ONE HEBREW FORM IS REORDERED, NOT REWRITTEN. In the second quotation under "§2 c7",
the atom אשכנז had its shin dot after its sheva. MAM-normal mark order puts the shin
dot first (mb_cmn/uni_denorm.py), and by Ben's decision of 2026-10-30, recorded in
doc/mam-normal-mark-order.md, a quotation in authored prose takes that order unless
it claims to be byte-accurate.

TWO KINDS OF LINK TO RETIRED HOSTS ARE REPOINTED:

* the links to the retired MAM-with-doc site, all but one of them to a verse, go to
  the same page and anchor in this site's MAM-with-doc/;
* the link to section 387 of the adaptation of Yeivin's Introduction goes to that
  section in this site's yeivin-itm/. Its anchor there is ns387, where the document's
  link has yeivin-numbered-section-387, an anchor that the site's page does not have.

Every other link is reproduced as it is, the one to a Google Sheet included. The links
into this site are relative, as Ben asked on 2026-11-11 of every link within the site.

INVISIBLE CHARACTERS. The document's 208 no-break spaces are ordinary spaces here, for
the reason that review_of_hebrew_reader_for_the_pentateuch.py gives. Its right-to-left
isolate, around the Hebrew title in footnote 2, is a <bdi> here, as every Hebrew run in
an English sentence is. Its 33 combining marks of Latin letters, such as the dot of an
"h" with a dot below, are composed with their letters (NFC).

THE REST IS HOUSE STYLE, not rewording:

* the $ keys that dollar_sub requires. Each renders the document's own spelling, apart
  from the names above. An italic name with no such key is urwotm_common.romanized.
* bold is author.emphasis, and the italic titles are author.book_title.
* the headword of a documentation note, blue in the document, has the color that MAM
  with doc gives it, which a dark color scheme lightens.
* a footnote's marker is on the baseline, and it and its note link to each other, as
  review_of_hebrew_reader_for_the_pentateuch.py explains.
* the tables have no borders, and the first row of each table of sigils is a header row,
  which a <th> makes bold.
* an image is as wide, against the line, as the document drew it: the document's line
  of 624 pixels is 40em here. Each image is a paragraph of its own, except the four
  for Proverbs 24:25, which the document has in one line.
"""

from urllib.parse import quote

from author_misc import urwotm_common
from mb_author import author
from mb_cmn import paths
from mb_cmn import site_links
from mb_misc import mb_html


def gen_html_file():
    """Write the page into the review's folder, and return its path."""
    cbody = [
        author.heading_level_1(_TITLE),
        author.heading_level_2(_H_INTRO),
        author.para(_INTRO_P01),
        author.para_cc(_INTRO_P02),
        author.para(_INTRO_P03),
        author.unordered_list(_INTRO_UL01),
        author.para(_INTRO_P04),
        author.heading_level_2(_H_GENERAL),
        author.heading_level_3(_H_OUTDATED),
        author.para(_OUTDATED_P01),
        author.heading_level_3(_H_BTJC),
        author.para(_BTJC_P01),
        author.unordered_list(_BTJC_UL01),
        author.heading_level_3(_H_PAPER),
        author.para(_PAPER_P01),
        author.heading_level_3(_H_DIGITAL),
        author.para(_DIGITAL_P01),
        author.heading_level_3(_H_PARATEXT),
        author.para(_PARATEXT_P01),
        author.para_for_img("List of Hebrew texts -- Paratext.png", width_em=20.0),
        author.para(_PARATEXT_P02),
        author.para(_PARATEXT_P03),
        author.heading_level_2(_H_QUIRKS),
        author.heading_level_3(_H_C01),
        author.para(_C01_P01),
        author.para(_ABSENT_FROM_DA_AT_MIQRA),
        author.heading_level_3(_H_C02),
        author.para(_BREUER_WAS_AWARE),
        author.para_for_img("Deut 32v15 ALVH -- Da-at Miqra.png", width_em=20.3),
        author.para(_C02_P01),
        author.para_for_img("Deut 32v17 ALH -- Da-at Miqra.png", width_em=22.0),
        author.para(_C02_P02),
        author.para_for_img("Deut 32v15 ALVH -- Aleppo page 4v.png", width_em=12.1),
        author.para_for_img("Deut 32v17 ALH -- Aleppo page 4v.png", width_em=12.6),
        author.para(_C02_P03),
        author.para(_C02_P04),
        author.std_table(
            [["15", _C02_MAM_NOTE01], ["17", _C02_MAM_NOTE02]], coldirs=("ltr", "rtl")
        ),
        author.para(_C02_P05),
        author.std_table(_C02_SIGLA01, coldirs=_COLDIRS_SIGLA, arg_to_troh=_HEAD_SIGLA),
        author.heading_level_3(_H_C03),
        author.para(_BREUER_WAS_AWARE),
        author.para_for_img("Isa 20v1 BJLX -- Da-at Miqra.png", width_em=21.7),
        author.heading_level_3(_H_C04),
        author.para(_C04_P01),
        author.para(_C04_P02),
        author.para_for_img("Neh 7v43 YJV3 -- JCA.png", width_em=14.1),
        author.para(_C04_P03),
        author.std_table([[_C04_MAM_NOTE01]], coldirs=("rtl",)),
        author.para(_C04_P04),
        author.std_table(_C04_SIGLA01, coldirs=_COLDIRS_SIGLA, arg_to_troh=_HEAD_SIGLA),
        author.heading_level_3(_H_C05),
        author.para(_ABSENT_FROM_DA_AT_MIQRA),
        author.heading_level_3(_H_C06),
        author.para(_C06_P01),
        author.std_table([[_C06_MAM_NOTE01]], coldirs=("rtl",)),
        author.para_for_img("Deut 2v9 AL0FCR -- Da-at Miqra.png", width_em=23.3),
        author.para_for_img("Deut 2v9 AL0FCR -- JCA.png", width_em=14.5),
        author.heading_level_3(_H_C07),
        author.para(_C07_P01),
        author.para_for_img("Gen 10v3 AJKNZ -- Sassoon 507 page 1.png", width_em=10.9),
        author.para(_C07_P02),
        author.para(_C07_P03),
        author.std_table([[_C07_MAM_NOTE01]], coldirs=("rtl",)),
        author.para_for_img("Gen 10v3 AJKNZ -- Da-at Miqra.png", width_em=19.9),
        author.para_for_img("Gen 10v3 AJKNZ -- JCA.png", width_em=10.1),
        author.para(_C07_P04),
        author.para(_C07_P05),
        author.blockquote(_C07_QUOTE01),
        author.blockquote(_C07_QUOTE02),
        author.para(_C07_P06),
        author.heading_level_3(_H_C08),
        author.para(_BREUER_WAS_AWARE),
        author.para_for_img("1Kgs 1v15 BF0JB3 -- Da-at Miqra.png", width_em=26.1),
        author.heading_level_3(_H_C09),
        author.para(_ABSENT_FROM_DA_AT_MIQRA),
        author.heading_level_3(_H_C10),
        author.para(_C10_P01),
        author.para(_ABSENT_FROM_DA_AT_MIQRA),
        author.heading_level_3(_H_C11),
        author.para(_ABSENT_FROM_DA_AT_MIQRA),
        author.heading_level_3(_H_C12),
        author.para(_C12_P01),
        author.para_for_img("Num 16v27 QRX -- Da-at Miqra.png", width_em=24.8),
        author.para_for_img("Num 16v27 QRX -- JCA.png", width_em=13.3),
        author.heading_level_3(_H_C13),
        author.para(_C13_P01),
        author.para_for_img("Isa 39v1 HHVA -- Da-at Miqra.png", width_em=31.8),
        author.para_for_img("Isa 39v1 HHVA -- BTJC.png", width_em=40.0),
        author.para_for_img("Isa 39v1 HHVA -- BTJC note 69.png", width_em=8.2),
        author.heading_level_3(_H_C14),
        author.para(_C14_P01),
        author.para_for_img("Ezek 16v47 VBFV3BVFYH7 -- Da-at Miqra.png", width_em=31.5),
        author.para_for_img("Ezek 16v47 VBFV3BVFYH7 -- BTJC.png", width_em=40.0),
        author.para(_C14_P02),
        author.para_for_img(
            "Ezek 16v47 VBFV3BVFYH7 -- Aleppo page 170r raking light.png", width_em=28.2
        ),
        author.heading_level_3(_H_C15),
        author.para(_C15_P01),
        author.para_for_img("Neh 7v48 XGBH -- Da-at Miqra.png", width_em=33.2),
        author.para_for_img("Neh 7v48 XGBH -- JCA.png", width_em=9.2),
        author.para_for_img("Neh 7v48 XGBH -- BTJC.png", width_em=40.0),
        author.heading_level_3(_H_C16),
        author.para(_C16_P01),
        author.para_for_img("Neh 11v17 MYKH -- Da-at Miqra.png", width_em=36.2),
        author.para_for_img("Neh 11v17 MYKH -- JCA.png", width_em=8.8),
        author.para_for_img("Neh 11v17 MYKH -- BTJC.png", width_em=40.0),
        author.para_for_img(
            "Neh 11v17 MYKH -- BTJC notes 34 and 35.png", width_em=40.0
        ),
        author.heading_level_3(_H_C17),
        author.para(_DA_AT_MIQRA_SUFFICES),
        author.para_for_img("Psalm 68v27 YHVH -- Da-at Miqra.png", width_em=34.8),
        author.para_for_img("Psalm 68v27 YHVH -- BTJC.png", width_em=40.0),
        author.para_for_img("Psalm 68v27 YHVH -- BTJC note 46.png", width_em=11.7),
        author.heading_level_3(_H_C18),
        author.para(_DA_AT_MIQRA_SUFFICES),
        author.para_for_img("2Kgs 12v22 VYVZBD -- Da-at Miqra.png", width_em=27.8),
        author.para_for_img("2Kgs 12v22 VYVZBD -- BTJC.png", width_em=40.0),
        author.heading_level_3(_H_C19),
        author.para(_DA_AT_MIQRA_SUFFICES),
        author.para_for_img("2Chr 6v42 MJYXY5 -- Da-at Miqra.png", width_em=24.4),
        author.para_for_img("2Chr 6v42 MJYXY5 -- BTJC.png", width_em=40.0),
        author.heading_level_3(_H_C20),
        author.para(_C20_P01),
        author.para_for_img("Gen 26v1 ABYML5 -- JCA.png", width_em=16.2),
        author.para(_C20_P02),
        author.para(_C20_P03),
        author.para(_C20_P04),
        author.heading_level_3(_H_C21),
        author.para(_ABSENT_FROM_DA_AT_MIQRA),
        author.para(_C21_P01),
        author.heading_level_3(_H_C22),
        author.para(_C22_P01),
        author.para(_ABSENT_FROM_DA_AT_MIQRA),
        author.para(_C22_P02),
        mb_html.para(
            [
                _img("Prov 24v25 EVB -- BHL Appendix A.png", width_em=11.2),
                _img("Prov 24v25 EVB -- LC.png", width_em=11.3),
                _img("Prov 24v25 EVB -- TV excerpt of LexATI.png", width_em=14.6),
                _img("Prov 24v25 EVB -- TV body text.png", width_em=7.4),
            ],
            {"class": "center"},
        ),
        author.para(_C22_P03),
        author.blockquote(_C22_QUOTE01),
        author.para(_C22_P04),
        author.para(_C22_P05),
        author.ordered_list(_C22_OL01),
        author.para(_C22_P06),
        author.table_c([mb_html.table_row(row) for row in _C22_TABLE01]),
        author.para(_C22_P07),
        author.ordered_list(_C22_OL02),
        author.para(_C22_P08),
        author.heading_level_3(_H_C23),
        author.para(_C23_P01),
        author.para_for_img("Exod 27v5 KRKB -- Da-at Miqra.png", width_em=19.1),
        author.para_for_img("Exod 27v5 KRKB -- JCA.png", width_em=11.8),
        author.heading_level_3(_H_C24),
        author.para(_C24_P01),
        author.para_for_img("Dan 1v4 MAV6 -- Da-at Miqra.png", width_em=18.2),
        author.para_for_img("Dan 1v4 MAV6 -- JCA.png", width_em=9.2),
        author.std_table([[_C24_MAM_NOTE01]], coldirs=("rtl",)),
        author.para(_C24_P02),
        author.para(_C24_P03),
        author.heading_level_3(_H_C25),
        author.para(_ABSENT_FROM_DA_AT_MIQRA),
        author.para(_C25_P01),
        author.para_for_img("Jer 7v30 NAV6 -- LC page F250A.png", width_em=24.1),
        author.heading_level_3(_H_C26),
        author.para(_C26_P01),
        author.para_for_img("Neh 1v6 PFVXVF -- Da-at Miqra.png", width_em=28.9),
        author.para_for_img("Neh 1v6 PFVXVF -- JCA.png", width_em=9.2),
        author.heading_level_2(_H_CONCL),
        author.para(_CONCL_P01),
        author.heading_level_2(_H_APPX),
        author.para(_APPX_P01),
        mb_html.horizontal_rule(),
        _note(1, _NOTE_1),
        _note(2, _NOTE_2),
        _note(3, _NOTE_3),
        _note(4, _NOTE_4),
        _note(5, _NOTE_5),
        _note(6, _NOTE_6),
    ]
    fname, _title = author.help_gen_html_file(
        __file__, (_OUT_DIR, _CSS_HREFS), _FNAME, _TITLE, cbody, viewport=True
    )
    return _OUT_DIR / fname


def _lemma(contents):
    """The headword of a documentation note, in the color that MAM with doc gives it."""
    return mb_html.span(contents, {"style": "color: light-dark(blue, lightblue)"})


def _img(name, width_em):
    """One of several images on a line, as author.para_for_img draws one alone."""
    return mb_html.img(
        {"src": quote(f"img/{name}"), "style": f"width: {width_em}em"},
    )


def _label(contents):
    """A cell of the first column of the table of the word's marks."""
    return mb_html.table_datum(contents)


def _centered(contents, rowspan=1):
    """A cell of that table's other columns, whose forms are read down a column."""
    span = {"rowspan": str(rowspan)} if rowspan > 1 else {}
    attr = {"dir": "rtl", "style": "text-align: center", **span}
    return mb_html.table_datum(contents, attr)


def _fn_ref(n):
    """Footnote n's marker in the text: a link to the note, on the baseline.

    As in review_of_hebrew_reader_for_the_pentateuch.py, whose _fn_ref says why.
    """
    return mb_html.anchor(f"[{n}]", {"id": f"fnref-{n}", "href": f"#fn-{n}"})


def _note(n, contents):
    """Footnote n: its marker, a link back to the text, then the note."""
    marker = mb_html.anchor(f"[{n}]", {"id": f"fn-{n}", "href": f"#fnref-{n}"})
    return author.para([marker, " ", contents])


_TITLE = "Review of “Textual Variants … B19a …”"
_FNAME = "index.html"
_OUT_DIR = paths.gh_pages_dir() / "textual-variants-review"
_PAGE = (_OUT_DIR / _FNAME).relative_to(paths.gh_pages_dir()).as_posix()
_CSS_HREFS = (
    site_links.site_href(_PAGE, "document.css"),
    site_links.site_href(_PAGE, "MAM-with-doc/misc/style.css"),
)
_COLDIRS_SIGLA = ("rtl", "ltr", "ltr")
_HEAD_SIGLA = ("$MAM", "TV", "")

_URL_TV = "https://doi.org/10.3989/sefarad.024.1225"
_URL_DA_AT_MIQRA = (
    "https://mosadharavkook.com/tag/%d7%93%d7%a2%d7%aa-%d7%9e%d7%a7%d7%a8%d7%90/"
)
_URL_WS_MAM = "https://he.wikisource.org/wiki/MAM"
_URL_UXLC = "https://tanach.us/"
_URL_DIGITAL_BIBLE_LIBRARY = "https://thedigitalbiblelibrary.org/whats-inside/"
_URL_ALEPPO_4V = "https://barhama.com/aleppocodex/?image=ALEPPO_CODEX_004v"
_URL_MWD = site_links.site_href(_PAGE, "MAM-with-doc/index.html")
_URL_MWD_DEUT_32_15 = site_links.site_href(_PAGE, "MAM-with-doc/A5-Deuter.html#c32v15")
_URL_MWD_DEUT_32_17 = site_links.site_href(_PAGE, "MAM-with-doc/A5-Deuter.html#c32v17")
_URL_CAIRO_18 = "https://www.nli.org.il/en/discover/manuscripts/hebrew-manuscripts/itempage?vid=MANUSCRIPTS&docId=PNX_MANUSCRIPTS990001740820205171"
_URL_UXLC_2023_09_14_8 = "https://tanach.us/Changes/2024.04.01%20-%20Changes/2024.04.01%20-%20Changes.xml?2023.09.14-8"
_URL_CAIRO_13 = "https://www.nli.org.il/en/discover/manuscripts/hebrew-manuscripts/itempage?vid=MANUSCRIPTS&docId=PNX_MANUSCRIPTS990001740770205171"
_URL_MWD_DEUT_2_9 = site_links.site_href(_PAGE, "MAM-with-doc/A5-Deuter.html#c2v9")
_URL_YEIVIN_ITM_387 = site_links.site_href(
    _PAGE, "yeivin-itm/yeivin_itm-376_393.html#ns387"
)
_URL_UXLC_NOTE_JOSH_10_12 = "https://tanach.us/Notes/Joshua/Joshua.10.12.3-c.html"
_URL_MWD_NUM_16_27 = site_links.site_href(_PAGE, "MAM-with-doc/A4-Numbers.html#c16v27")
_URL_ALEPPO_170R = "https://barhama.com/aleppocodex/?image=ALEPPO_CODEX_170r"
_URL_MWD_NEH_7_48 = site_links.site_href(_PAGE, "MAM-with-doc/FB-Nehemiah.html#c7v48")
_URL_MWD_NEH_11_17 = site_links.site_href(_PAGE, "MAM-with-doc/FB-Nehemiah.html#c11v17")
_URL_UXLC_NOTE_GEN_26_1 = "https://tanach.us/Notes/Genesis/Genesis.26.1.14-t.html"
_URL_MWD_GEN_26_1 = site_links.site_href(_PAGE, "MAM-with-doc/A1-Genesis.html#c26v1")
_URL_UXLC_2022_08_31_1 = "https://tanach.us/Changes/2022.12.07%20-%20Changes/2022.12.07%20-%20Changes.xml?2022.08.31-1"
_URL_UXLC_2023_06_09_25 = "https://tanach.us/Changes/2023.10.19%20-%20Changes/2023.10.19%20-%20Changes.xml?2023.06.09-25"
_URL_MWD_EXOD_27_5 = site_links.site_href(_PAGE, "MAM-with-doc/A2-Exodus.html#c27v5")
_URL_UXLC_NOTE_EXOD_27_5 = "https://tanach.us/Notes/Exodus/Exodus.27.5.4-t.html"
_URL_LC_F250A = "https://manuscripts.sefaria.org/leningrad-color/BIB_LENCDX_F250A.jpg"
_URL_MWD_NEH_1_6 = site_links.site_href(_PAGE, "MAM-with-doc/FB-Nehemiah.html#c1v6")
_URL_SHEET_OF_QUIRKS = "https://docs.google.com/spreadsheets/u/0/d/1j3muuBh17zNVzUqeV9bplLjrgQ_y1Hbdgh_ww51Z2BU/edit"
_URL_WS_SOURCES_WRITINGS = "https://he.wikisource.org/wiki/%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98:%D7%9E%D7%91%D7%95%D7%90_%D7%9C%D7%9E%D7%A7%D7%A8%D7%90_%D7%A2%D7%9C_%D7%A4%D7%99_%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94/%D7%A0%D7%A1%D7%A4%D7%97%D7%99%D7%9D#%D7%9B%D7%AA%D7%91%D7%99%D6%BE%D7%94%D7%99%D7%93_%D7%9C%D7%9B%D7%AA%D7%95%D7%91%D7%99%D7%9D"
_URL_WS_SOURCES_TORAH = "https://he.wikisource.org/wiki/%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98:%D7%9E%D7%91%D7%95%D7%90_%D7%9C%D7%9E%D7%A7%D7%A8%D7%90_%D7%A2%D7%9C_%D7%A4%D7%99_%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94/%D7%A0%D7%A1%D7%A4%D7%97%D7%99%D7%9D#%D7%9B%D7%AA%D7%91%D7%99%D6%BE%D7%94%D7%99%D7%93_%D7%9C%D7%AA%D7%95%D7%A8%D7%94"

_DA_AT_MIQRA = author.book_title("Da-at Miqra")
_JERUSALEM_CROWN = author.book_title("Jerusalem Crown")
_N = urwotm_common.romanized("n")
_M = urwotm_common.romanized("m")
_X = urwotm_common.romanized("X")
_XASER = urwotm_common.romanized("ḥaser")
_MAPPIQ = urwotm_common.romanized("mappiq")
_XOLEM = urwotm_common.romanized("ḥolem")
_TET_WITH_DOT = urwotm_common.romanized("ṭet")
_SHUREQ_WITH_CIRCUMFLEX = urwotm_common.romanized("shûreq")
_BET_WITH_CIRCUMFLEX = urwotm_common.romanized("bêt")
_WAW = urwotm_common.romanized("waw")
_TET = urwotm_common.romanized("tet")
_SILLUQ = urwotm_common.romanized("silluq")
_UM_UM = urwotm_common.romanized("um’ûm")

_ABSENT_FROM_DA_AT_MIQRA = [
    "It is notable that this quirk is absent from ",
    _DA_AT_MIQRA,
    ".",
]
_BREUER_WAS_AWARE = [
    "We can see that Breuer was aware of this quirk in μL, from his entry in ",
    _DA_AT_MIQRA,
    ":",
]
_DA_AT_MIQRA_SUFFICES = [
    "I excerpt ",
    _DA_AT_MIQRA,
    " and BTJC below, not to point out any fault in TV but just to show that ",
    _DA_AT_MIQRA,
    " often suffices even if BTJC is unavailable:",
]

_H_INTRO = "Introduction"
_INTRO_P01 = [
    "This document reviews the following ",
    author.anchor_h("article", _URL_TV),
    " by Edson de Faria Francisco:",
]
_INTRO_P02 = [
    "Textual Variants between the Leningrad Codex B19a and Other Masoretic",
    " Sources",
    mb_html.line_break(),
    "in the ",
    author.book_title("Léxico do Antigo Testamento Interlinear Hebraico-Português"),
    ":",
    mb_html.line_break(),
    "New Insights in the Hebrew Lexicography",
    _fn_ref(1),
]
_INTRO_P03 = (
    "That article (I’ll call it TV) presents careful research on 26 quirks in"
    " μL (manuscript L). Despite much good research within, it has limitations"
    " I will discuss, including the following:"
)
_INTRO_UL01 = [
    "Use of outdated sources (BHK, and possibly even $BHS).",
    ["Lack of context in use of Breuer’s BTJC.", _fn_ref(2)],
    [
        "Non-use of relevant paper sources (notably ",
        author.anchor_h(_DA_AT_MIQRA, _URL_DA_AT_MIQRA),
        ").",
    ],
    [
        "Non-use of relevant digital sources (notably ",
        author.anchor_h("$MAM", _URL_WS_MAM),
        " and ",
        author.anchor_h("$UXLC", _URL_UXLC),
        ").",
    ],
    "Lack of context in citation of Paratext’s Tanakh.",
    "Some misreadings of manuscripts.",
]
_INTRO_P04 = (
    "I’ll discuss some of these problems in general and then I’ll review each"
    " of the 26 quirks."
)
_H_GENERAL = "General discussion"
_H_OUTDATED = "Outdated sources"
_OUTDATED_P01 = (
    "Throughout TV, BHK is cited, but I don’t see why this outdated source is"
    " relevant. Sometimes BHK is relevant for historical reasons. For"
    " instance, BHK can help understand the origins of $BHS. But TV doesn’t"
    " seem to use BHK for historical reasons. Even $BHS is now outdated in"
    " many ways, at least with respect to its Masoretic scholarship, which is"
    " usually all that is relevant to TV. $BHS reflects the best Masoretic"
    " scholarship of the 19th and early 20th centuries, but nothing later."
    " $BHS’s Masoretic scholarship rarely if ever provides anything not"
    " present in recent sources, and $BHS lacks much that is present in recent"
    " sources. (The most relevant recent sources are Dotan’s BHL and various"
    " works by Breuer.)"
)
_H_BTJC = "Lack of context in use of BTJC"
_BTJC_P01 = [
    "Context is lacking in TV’s many reports of a pointing quirk being absent",
    " from Breuer’s list in BTJC. The context that is lacking is the purpose",
    " of that list. As noted in TV,",
    _fn_ref(3),
    " the main purpose of that list is to explain the ",
    author.emphasis("spelling"),
    " (i.e. lettering) decisions of the ",
    _JERUSALEM_CROWN,
    ". Thus it is not surprising that this list lacks all of the ",
    author.emphasis("pointing"),
    " quirks covered in TV. Yet, TV invariably reports each pointing quirk as",
    " absent from BTJC. Each such report is uninformative and perhaps even",
    " misleading, as it could be taken to imply an oversight by Breuer. I",
    " think TV should have done one of the following:",
]
_BTJC_UL01 = [
    "Refrained from reporting any pointing quirks as missing from BTJC.",
    [
        "Supplied some context when making such a report, e.g. “This quirk is not",
        " listed in BTJC but we would not expect it to be listed, as it does not",
        " concern spelling”.",
    ],
]
_H_PAPER = "Non-use of relevant paper sources"
_PAPER_P01 = [
    "Throughout TV, an important source by Breuer is not used: his notes in",
    " the ",
    _DA_AT_MIQRA,
    " series. In ",
    _DA_AT_MIQRA,
    ", unlike BTJC, we would expect all quirks in μL to be listed, whether in",
    " pointing or in spelling. In practice, many quirks in μL are not listed",
    " in ",
    _DA_AT_MIQRA,
    ". But when one is not listed, we assume that is an oversight by Breuer.",
    " It is of course possible that on occasion he was aware of a quirk but",
    " did not deem it worthy of inclusion in ",
    _DA_AT_MIQRA,
    ", but that seems unlikely. In looking at what is listed and not listed,",
    " there does not seem to be any pattern that would indicate some quirks as",
    " being deemed too minor to be worthy of inclusion.",
]
_H_DIGITAL = "Non-use of relevant digital sources"
_DIGITAL_P01 = [
    "I am biased since I work on both ",
    author.anchor_h("$MAM", _URL_WS_MAM),
    " and ",
    author.anchor_h("$UXLC", _URL_UXLC),
    ". But I think I demonstrate (in my discussion of individual quirks) that",
    " more than just self-promotion is at work in my suggestion that TV would",
    " have benefitted from these sources.",
]
_H_PARATEXT = "Lack of context in citation of Paratext’s Tanakh"
_PARATEXT_P01 = [
    "TV cites the Paratext UBS Translation Software in its discussion of four",
    " quirks in μL. It is unclear to me which digital Tanakh is being cited",
    " here, since Paratext offers more than one (provided by the ",
    author.anchor_h("Digital Bible Library", _URL_DIGITAL_BIBLE_LIBRARY),
    "). E.g.:",
]
_PARATEXT_P02 = [
    "Because I don’t know which Tanakh TV is referring to, I’ll just call it",
    " “Paratext’s Tanakh.” Though TV notes that Paratext’s Tanakh is based",
    " on $BHS, this misleadingly suggests that Paratext’s Tanakh is a somewhat",
    " independent source, i.e. this misleadingly suggests that Paratext’s",
    " Tanakh is an edition that, though based on $BHS, has an independent set of",
    " editorial decisions, and therefore is worthy of independent",
    " (confirmatory) citation. I am almost sure that this is not the case. I",
    " am almost sure that Paratext’s Tanakh is simply an unedited version of",
    " $WLC. $WLC is merely a transcription of $BHS, not an edition derived from",
    " $BHS. While more recent versions of $WLC have started to incorporate",
    " some changes from $BHQ, and $WLC occasionally diverges from $BHS for",
    " other reasons (including by accident), I would still not consider any",
    " version of $WLC to be an independent edition of Tanakh. While this point",
    " is a question of taste, my main point is not a question of taste:",
    " strictly speaking Paratext has no edition of Tanakh, independent of $BHS",
    " or otherwise. Rather, Paratext ",
    author.emphasis("provides"),
    " several editions of Tanakh (all probably a version of $WLC), and whichever",
    " one of those was used in TV (and used by LéxATI) should have been cited",
    " directly.",
]
_PARATEXT_P03 = (
    "To be clear, I mean to cast no aspersions on Paratext’s Tanakh; I just"
    " mean to point out what it (likely) is: $WLC. And I mean to suggest that"
    " it should have been cited more directly. More generally, I have nothing"
    " but respect for the Paratext software as a whole. It impressed me during"
    " my use of it as part of the team preparing the new (2023) $JPS English"
    " Tanakh."
)
_H_QUIRKS = "Individual Quirks"
_H_C01 = ["§1 c1: 1 Kings 1:13 ", author.unpointed("אדניהו")]
_C01_P01 = [
    "(The heading above and many others use the syntax §",
    _N,
    " c",
    _M,
    " to mean “section ",
    _N,
    " of 6 sections in TV, case ",
    _M,
    " of 26 cases total”.)",
]
_H_C02 = ["§1 c2: Deut 32:15 ", author.unpointed("אלוה")]
_C02_P01 = [
    "TV mistakenly claims that μA has a ",
    _XASER,
    " spelling here, i.e. claims that μA has ",
    author.hbo("אֱלֹהַּ"),
    " rather than ",
    author.hbo("אֱלוֹהַּ"),
    ". This mistake probably comes from the nearby ",
    _XASER,
    " spelling of this word, in verse 17. In both verses, μL lacks the",
    " expected ",
    _MAPPIQ,
    " in its $hehe. Breuer, in ",
    _DA_AT_MIQRA,
    ", notes the verse 17 case as follows:",
]
_C02_P02 = [
    "Here are images of the two words in question, from lines 2 and 4 of ",
    author.anchor_h("page 4b of μA", _URL_ALEPPO_4V),
    ":",
]
_C02_P03 = [
    "There is some visible evidence that the ",
    _XASER,
    " form in verse 17 in μA was corrected from an original $malei form. This",
    " evidence includes the abnormal width of the $hehe, some sort of defect",
    " (possibly from erasure) in the middle of the $hehe, and what appears to",
    " be the remains of an earlier, superseded ",
    _MAPPIQ,
    " in an earlier $hehe. But all this speculation is only tangentially",
    " relevant to the issue at hand.",
]
_C02_P04 = [
    "A source that TV might have benefitted from is $MAM: ",
    author.book_title("Miqra According to the Masorah"),
    " (",
    author.unpointed("מקרא על פי המסורה"),
    "). In particular, TV might have benefitted from an edition showing $MAM’s",
    " documentation. ",
    author.anchor_h("One such edition", _URL_MWD),
    " is called “$MAM with doc”. For example, as shown below, for the verses",
    " in question (",
    author.anchor_h("15", _URL_MWD_DEUT_32_15),
    " and ",
    author.anchor_h("17", _URL_MWD_DEUT_32_17),
    "), $MAM provides evidence from some manuscripts not cited in TV. Also,",
    " $MAM expresses uncertainty (“",
    author.unpointed("ש?"),
    "”) as to whether, as TV claims, μS5 shares μL’s quirk here.",
]
_C02_MAM_NOTE01 = [
    _lemma(author.hbo("אֱל֣וֹהַּ")),
    " =א,ל1,ש?,ש1,ק3,ל3?,ל9 וכמו כן בדפוסים וקורן",
    author.unordered_list(
        [
            ["ל!,ש?=", author.hbo("אֱל֣וֹהַ"), " (חסרה נקודת מפיק באות ה״א)"],
            "הערות ברויאר ודותן",
        ]
    ),
]
_C02_MAM_NOTE02 = [
    _lemma(author.hbo("אֱלֹ֔הַּ")),
    " =ל1,ש,ש1,ק3,ל3,ל9 וכמו כן בדפוסים וקורן (גם בכתי״ש ניתן לראות בקושי את",
    " המפיק למרות הספק שרשם ברויאר)",
    author.unordered_list(
        [
            ["ל!=", author.hbo("אֱלֹ֔הַ"), " (חסרה נקודת מפיק באות ה״א)"],
            "הערות ברויאר ודותן",
        ]
    ),
]
_C02_P05 = [
    "The table below lists the meaning of $MAM’s sigils used above, as",
    " documented in $MAM’s ",
    author.anchor_h("sources for the Torah", _URL_WS_SOURCES_TORAH),
    ". (As usual, what TV calls M",
    mb_html.sup(_X),
    " I call μ",
    _X,
    ".)",
]
_C02_SIGLA01 = [
    ["ל1", "μL1", "Firkovich B17"],
    ["ש", "μS5", "Sassoon 507"],
    ["ש1", "μS1", "Sassoon 1053"],
    ["ק3", "—", author.anchor_h("Cairo 18", _URL_CAIRO_18)],
    ["ל3", "—", "EVR-II-B-10"],
    ["ל9", "—", "EVR-II-B-59"],
]
_H_C03 = ["§1 c3: Isaiah 20:1 ", author.unpointed("בשלח")]
_H_C04 = ["§1 c4: Neḥemiah 7:43 ", author.unpointed("ישוע")]
_C04_P01 = [
    "Another source that TV might have benefitted from is ",
    author.anchor_h("$UXLC", _URL_UXLC),
    ". With respect to the word in question here (and hundreds of others),",
    " $UXLC is a more faithful representation of μL than the GBS",
    _fn_ref(4),
    " “BH-” series (BHK, $BHS, and $BHQ). ",
    author.anchor_h("This recent change", _URL_UXLC_2023_09_14_8),
    " to $UXLC by Daniel Holman is relevant.",
]
_C04_P02 = [
    "Here another important source by Breuer is not used by TV: the list of",
    " quirks that appears in an appendix to the ",
    _JERUSALEM_CROWN,
    " itself (we’ll call this appendix JCA). Since TV is focused on μL, this",
    " list is usually only relevant to TV in places where μA is missing. This",
    " quirk appears in JCA as follows:",
]
_C04_P03 = "Again, $MAM might have been of some use here:"
_C04_MAM_NOTE01 = [
    _lemma(author.hbo("בְּנֵֽי־יֵשׁ֧וּעַ")),
    " =ק-מ,ב1 ובדפוסים",
    author.unordered_list(
        [
            ["ל!=", author.hbo("בְּנֵֽי־יֵשׁ֧וּע"), " (חסר פתח גנוב באות עי״ן)"],
            "הערות ברויאר ודותן",
        ]
    ),
]
_C04_P04 = [
    "The table below lists the meaning of $MAM’s sigils used above, as",
    " documented in $MAM’s ",
    author.anchor_h("sources for the Writings", _URL_WS_SOURCES_WRITINGS),
    ":",
]
_C04_SIGLA01 = [
    ["ב1", "μ2375", "British Library, Or. 2375"],
    ["ק-מ", "μY", "Cambridge, Add. 1753"],
    ["ק13", "—", author.anchor_h("Cairo 13", _URL_CAIRO_13)],
]
_H_C05 = ["§2 c5: Judges 19:23 ", author.unpointed("אל־ביתי")]
_H_C06 = ["§2 c6: Deut 2:9 ", author.unpointed("אל־תצר")]
_C06_P01 = [
    "From ",
    author.anchor_h("$MAM", _URL_MWD_DEUT_2_9),
    ", ",
    _DA_AT_MIQRA,
    ", and JCA:",
]
_C06_MAM_NOTE01 = [
    _lemma(author.hbo("אַל־תָּ֙צַר֙")),
    " =ל1,ש,ש1,ק3,ו?,ל3 וכמו כן בדפוסים וקורן",
    author.unordered_list(
        [
            ["ל!=", author.hbo("אֶל־תָּ֙צַר֙"), ' ("אל" בסגול)'],
            "הערות ברויאר ודותן והמקליד",
        ]
    ),
]
_H_C07 = ["§2 c7: Gen 10:3 ", author.unpointed("אשכנז")]
_C07_P01 = (
    "I disagree with TV’s claim that μS5 has $xataf_patax under $kaf. Here’s"
    " an image of this word (page 1, end of column 1):"
)
_C07_P02 = (
    "Only one of the two dots (probably the lower of the two) of the $shewa"
    " in question is clearly visible. No trace of any $patax-like mark is"
    " visible. Thus the two most likely interpretations of the pointing of"
    " the $kaf in question are either simple $shewa or $xiriq. A $xiriq seems"
    " unlikely, from context. Thus we are left with simple $shewa as the most"
    " likely pointing. I should add that in my view, the $patax under the"
    " $nun is broken, but I suppose its first (right) part could be"
    " considered an independent mark corresponding to part of a $patax part"
    " of a $xataf_patax belonging to the $kaf. This seems far-fetched, but I"
    " thought I should at least acknowledge it."
)
_C07_P03 = [
    "$MAM brings not only μS5 (",
    author.unpointed("ש"),
    ") but also some other manuscripts in support of the simple $shewa. (Note",
    " that $MAM uses a simple $shewa with a ",
    urwotm_common.romanized("varika"),
    " when that $shewa is a $xataf_shewa in one or more manuscripts of",
    " interest.) ",
    _DA_AT_MIQRA,
    " notes the $xataf_patax of μL and notes the simple $shewa of μS5 (",
    author.unpointed("ש"),
    ") and the second Rabbinic Bible (BibRab",
    mb_html.sup("2"),
    " in TV) (",
    author.unpointed("ד"),
    "). JCA notes this quirk in μL. All three sources are shown below.",
]
_C07_MAM_NOTE01 = [
    _lemma(author.hbo("אַשְׁכְּﬞנַ֥ז")),
    " =ל1,ש,ק3 (אין חטף) וכמו כן בתיגאן ובכתבי־יד ספרדים ובדפוסים",
    author.unordered_list(
        [
            ["ל=", author.hbo("אַשְׁכֲּנַ֥ז"), " (חטף)"],
            "הערת ברויאר",
        ]
    ),
]
_C07_P04 = [
    "Moving on from this μS5 issue, I am gratified to see that TV references",
    " Yeivin on this topic. Yet, TV’s alternation, in its transliteration,",
    " between ",
    urwotm_common.romanized("Ash"),
    author.emphasis(urwotm_common.romanized("ke")),
    urwotm_common.romanized("naz"),
    " and ",
    urwotm_common.romanized("Ash"),
    author.emphasis(urwotm_common.romanized("ka")),
    urwotm_common.romanized("naz"),
    ", depending on whether simple $shewa or $xataf_patax is present,",
    " suggests that TV misunderstands (or disagrees with) other nearby",
    " sections of Yeivin, such as ",
    author.anchor_h("#387", _URL_YEIVIN_ITM_387),
    " (pages 281–82). By my understanding of Yeivin, these transliterations,",
    " assuming they are intended to be phonetic, create a false difference",
    " between the simple $shewa and $xataf_patax versions of this word. These",
    " two pointings differ only in that the $xataf_patax pointing is more",
    " phonetically explicit than the simple $shewa pointing. In this context,",
    " a simple $shewa indicates a vowel of the same quality and length as a",
    " $xataf_patax. The only surprise is why this word got a more",
    " phonetically explicit pointing than expected.",
]
_C07_P05 = (
    "A third and final issue surrounds TV’s statement that Dotan does not"
    " include this Gen 10:3 word in his Appendix A list. Without context, this"
    " could be taken to imply an oversight by Dotan. Whereas, he simply found"
    " it acceptable to include this feature in the body text of BHL. This is"
    " stated in the very next sentence of TV, but only stated indirectly."
    " Referring to BHL’s Appendix A as “Dotan’s list” and referring to the BHL"
    " body text as simply “BHL” obscures the fact that TV is talking about two"
    " parts of a single publication here. Here are the relevant sentences:"
)
_C07_QUOTE01 = [
    "Dotan [does] not record in [his] lists [",
    author.unpointed("אשכנז"),
    "] with such a method of vocalisation in the Codex μL.",
]
_C07_QUOTE02 = [
    "The [...] BHL [edition reproduces] the original wording of the Codex μL,",
    " as ",
    author.hbo("אַשְׁכֲּנַז"),
    " [...].",
]
_C07_P06 = [
    "TV uses more holistic (and therefore better) phrasing elsewhere, as in",
    " “Dotan does not record the occurrence in his list, as he adopts the",
    " original spelling of [...] μL in the BHL”.",
    _fn_ref(5),
]
_H_C08 = ["§2 c8: 1 Kings 1:15 ", author.unpointed("בת־שבע")]
_H_C09 = ["§2 c9: Judges 15:14 ", author.unpointed("ופלשתים")]
_H_C10 = ["§2 c10: Joshua 10:12 ", author.unpointed("יהושע")]
_C10_P01 = [
    author.anchor_h("This c-note", _URL_UXLC_NOTE_JOSH_10_12),
    " in $UXLC by Daniel Holman is relevant.",
]
_H_C11 = ["§2 c11: Job 37:6 ", author.unpointed("לשלג")]
_H_C12 = ["§2 c12: Numbers 16:27 ", author.unpointed("־קרח")]
_C12_P01 = [
    "This quirk is noted in ",
    author.anchor_h("$MAM", _URL_MWD_NUM_16_27),
    ", ",
    _DA_AT_MIQRA,
    ", and JCA:",
]
_H_C13 = ["§3 c13: Isaiah 39:1 ", author.unpointed("ההוא/-יא")]
_C13_P01 = [
    "It is perhaps worth noting here (though I think it is fine that it is not",
    " noted in TV) that ",
    _DA_AT_MIQRA,
    " has almost as much info about this quirk as BTJC. (It is perhaps worth",
    " noting because ",
    _DA_AT_MIQRA,
    " may be more available than BTJC to many scholars, and such examples show",
    " that ",
    _DA_AT_MIQRA,
    " often suffices even if BTJC is unavailable.) I excerpt ",
    _DA_AT_MIQRA,
    " and BTJC below:",
]
_H_C14 = ["§3 c14: Ezekiel 16:47 ", author.unpointed("ובתועבותיהן/וכ-")]
_C14_P01 = [
    "Again I excerpt ",
    _DA_AT_MIQRA,
    " and BTJC below, not to point out any fault in TV but just to show that ",
    _DA_AT_MIQRA,
    " often suffices even if BTJC is unavailable:",
]
_C14_P02 = [
    "Below is a “raking light” image of this word from μA ",
    author.anchor_h("page 170a", _URL_ALEPPO_170R),
    " col 3 line 18. The speculation of an erasure transforming ",
    author.unpointed("ב"),
    " to ",
    author.unpointed("כ"),
    " is well supported by this “raking light” image. I think this image has",
    " only recently become widely available.",
]
_H_C15 = ["§3 c15: Neḥemiah 7:48 ", author.unpointed("חגבה/-א")]
_C15_P01 = [
    "This quirk is noted by ",
    author.anchor_h("$MAM", _URL_MWD_NEH_7_48),
    ". Also, I excerpt ",
    _DA_AT_MIQRA,
    ", JCA, and BTJC below, not to point out any fault in TV but just to show",
    " that ",
    _DA_AT_MIQRA,
    " or JCA often suffice even if BTJC is unavailable:",
]
_H_C16 = ["§3 c16: Neḥemiah 11:17 ", author.unpointed("מיכה/-א")]
_C16_P01 = [
    "This quirk is noted by ",
    author.anchor_h("$MAM", _URL_MWD_NEH_11_17),
    ". Also, I excerpt ",
    _DA_AT_MIQRA,
    ", JCA, and BTJC below, not to point out any fault in TV but just to show",
    " that ",
    _DA_AT_MIQRA,
    " or JCA often suffice even if BTJC is unavailable:",
]
_H_C17 = ["§4 c17: Psalm 68:27 ", author.unpointed("יהוה/אדני")]
_H_C18 = ["§4 c18: 2 Kings 12:22 ", author.unpointed("ויוזבד/-כר")]
_H_C19 = ["§4 c19: 2 Chronicles 6:42 ", author.unpointed("משיחיך/-חך")]
_H_C20 = ["§5 c20: Genesis 26:1 ", author.unpointed("אבימלך")]
_C20_P01 = [
    "It is notable that this quirk is absent from ",
    _DA_AT_MIQRA,
    ". This quirk is noted in ",
    author.anchor_h("$UXLC", _URL_UXLC_NOTE_GEN_26_1),
    " (Steven Salisbury), ",
    author.anchor_h("$MAM", _URL_MWD_GEN_26_1),
    ", and JCA:",
]
_C20_P02 = [
    "I do not understand the following speculation in TV, since BTJC is almost",
    " exclusively concerned with spelling not pointing: “Breuer does not point",
    " out the variant [",
    author.hbo("מּ"),
    "] in [BTJC], possibly because he considers that it is not a diacritic,",
    " but a mere stain on the parchment.” It is far more likely that Breuer",
    " does not point out this variant because such variants are out of the",
    " scope of BTJC. This is a particularly explicit example of TV’s lack of",
    " context in its use of BTJC.",
]
_C20_P03 = [
    "The following statement in TV gives too much benefit of the doubt to BHK",
    " and $BHQ: “The BHK and the $BHQ editions do not dedicate any observation",
    " in their critical apparatus to [",
    author.hbo("מּ"),
    "], certainly because they consider that it is only a stain on the",
    " parchment.” I think it is far from certain that this issue was",
    " intentionally excluded (as not worthy of mention) by the respective",
    " editors of BHK and $BHQ.",
]
_C20_P04 = (
    "On the bright side, TV’s citation of Golinets is commendable. This work"
    " deserves all the attention it can get."
)
_H_C21 = ["§5 c21: 1 Kings 1:45 ", author.unpointed("הנביא")]
_C21_P01 = [
    author.anchor_h("This recent change", _URL_UXLC_2022_08_31_1),
    " to $UXLC by Daniel Holman is relevant.",
]
_H_C22 = ["§5 c22: Proverbs 24:25 ", author.unpointed("טוב")]
_C22_P01 = [
    author.anchor_h("This recent change", _URL_UXLC_2023_06_09_25),
    " to $UXLC by Daniel Holman is relevant.",
]
_C22_P02 = [
    "Here is the entry in BHL’s Appendix A, an image from μL, and two places",
    " in TV:",
    _fn_ref(6),
]
_C22_P03 = "TV states the same summary of this word in μL twice:"
_C22_QUOTE01 = [
    "[...] vocalic signals ",
    _XOLEM,
    " in the letter ",
    _TET_WITH_DOT,
    ", ",
    _SHUREQ_WITH_CIRCUMFLEX,
    " and $dagesh in the character ",
    _BET_WITH_CIRCUMFLEX,
    mb_html.line_break(),
    "[...] diacritics: ",
    _XOLEM,
    " in the character ",
    _TET_WITH_DOT,
    ", ",
    _SHUREQ_WITH_CIRCUMFLEX,
    ", and $dagesh in the letter ",
    _BET_WITH_CIRCUMFLEX,
]
_C22_P04 = [
    "I assume that TV uses ",
    _SHUREQ_WITH_CIRCUMFLEX,
    " as a (confusing) shorthand for “",
    _SHUREQ_WITH_CIRCUMFLEX,
    " dot in the letter ",
    _WAW,
    "”.",
]
_C22_P05 = (
    "There are surprisingly many issues at play in this short and"
    " usually-simple word. Some issues are discussed by TV, and some are not."
)
_C22_OL01 = [
    [
        "Is there an intentional dot above the ",
        _TET,
        ", albeit connected to the ",
        _TET,
        "? If so, and if we must give it an owner, who owns it: the ",
        _TET,
        " or the $vav? In other words, is the dot somehow a $xolam_xaser dot on",
        " the ",
        _TET,
        "? Or is it the expected $xolam_malei dot (on the $vav)?",
    ],
    [
        "If we must give the ",
        _SILLUQ,
        " an owner, who owns it: the ",
        _TET,
        ", as expected, or the $vav?",
    ],
    (
        "Is there an intentional dot in the $vav? If so, and if we must give it a"
        " meaning, is it an unexpected $shuruq dot or is it an unexpected"
        " $dagesh_xazaq?"
    ),
    [
        "Is there an intentional dot in the $bet? If so, and if we must give it a",
        " meaning, presumably it is somehow a ",
        urwotm_common.romanized("dagesh qal"),
        ". But how do we reconcile that with the clear $rafeh over the $bet?",
    ],
]
_C22_P06 = "Below is a table summarizing where Dotan and TV “land” on these issues:"
_C22_TABLE01 = [
    [
        _label(""),
        _centered(author.hbo("טוֹב/טֹוב")),
        _centered(author.hbo("טֽוב/טוֽב")),
        _centered(author.hbo("טוב/טוּב")),
        _centered(author.hbo("טובֿ/טובּֿ")),
    ],
    [
        _label("Dotan"),
        _centered(author.hbo("וֹ")),
        _centered("?", rowspan=2),
        _centered(author.hbo("וּ"), rowspan=2),
        _centered(author.hbo("בֿ")),
    ],
    [_label("TV"), _centered(author.hbo("טֹ")), _centered(author.hbo("בּֿ"))],
]
_C22_P07 = "We can “narrate” this table as follows:"
_C22_OL02 = [
    [
        "Dotan & TV split as to who owns the dot above the ",
        _TET,
        ", with Dotan favoring the $vav.",
    ],
    [
        "Dotan places the ",
        _SILLUQ,
        " ambiguously (to my eye at least). TV is ambiguous in a different (and",
        " possibly accidental) way, placing the ",
        _SILLUQ,
        " below the ",
        _TET,
        " in LéxATI but below the $vav in the body text.",
    ],
    "Dotan & TV agree that there is a dot in the $vav.",
    (
        "Dotan & TV split as to whether there is an intentional dot in the $bet."
        " One could say that Dotan lets the $rafeh “win”."
    ),
]
_C22_P08 = (
    "These are all reasonable things to disagree about. The only objective"
    " problem with TV’s discussion of this word is that TV ignores the $rafeh."
    " Ignoring it is a mistake; noting it but deciding that it “loses” to the"
    " dot in the $bet is a matter of opinion."
)
_H_C23 = ["§5 c23: Exodus 27:5 ", author.unpointed("כרכב")]
_C23_P01 = [
    "This quirk is noted in ",
    author.anchor_h("$MAM", _URL_MWD_EXOD_27_5),
    ", ",
    author.anchor_h("$UXLC", _URL_UXLC_NOTE_EXOD_27_5),
    " (Daniel Holman), ",
    _DA_AT_MIQRA,
    " and JCA:",
]
_H_C24 = ["§6 c24: Daniel 1:4 ", author.unpointed("מאום")]
_C24_P01 = [
    "This is how this quirk is noted in three sources: ",
    _DA_AT_MIQRA,
    ", JCA, and $MAM:",
]
_C24_MAM_NOTE01 = [
    _lemma(author.hbo("מאֿוּם֩")),
    " (קו״כ-אם) ל-קרי,ק13-קרי=",
    author.hbo("מוּם֩"),
    author.unordered_list(
        [
            [
                "=פטרבורג-EVR-II-B-55,ש2 (סימן רפה באות אל״ף ונקודת שורוק באות וי״ו); אין",
                " בהם הערת קרי.",
            ],
            [
                "ל-כתיב=",
                author.hbo("מֻאֿוּם֩"),
                " (נקודות של קובוץ באות מ״ם ושורוק באות וי״ו)",
            ],
            ["ק13-כתיב=", author.hbo("מֻאֿום֩"), " (נקודת שורוק באות וי״ו)"],
            ["ש1,ב1,ק-מ=", author.hbo("מאוּם֩"), " (אין סימן רפה ואין הערת קרי)"],
            "קורן, ברויאר, סימנים, מכון ממרא",
        ]
    ),
]
_C24_P02 = [
    "The following claim seems far-fetched to me: “The pronunciation of the",
    " word according to the vocalisation of [...] μL is ",
    _UM_UM,
    "”. If this is not a typo, this claim needs some justifying argument to be",
    " made for it, but no such argument is offered. Less far-fetched but I",
    " think still needing correction (or justification) is the claim, “the",
    " pronunciation of [...] ",
    author.hbo("מאוּם"),
    " [...], is ",
    urwotm_common.romanized("m’ûm"),
    "”. In both cases, I assume that the apostrophe represents a glottal stop",
    " whose source is the dubious interpretation of the $alef as consonantal.",
    " This question, as important as it is, pales in comparison to the",
    " extraordinary initial ",
    urwotm_common.romanized("u"),
    " sound in the transcription ",
    _UM_UM,
    ".",
]
_C24_P03 = (
    "Relatedly, I think TV should have transcribed the $rafeh on the $alef."
    " Although $rafeh is often superfluous, in this case it is rather"
    " important. The word’s pointing is still confusing with it, but at least"
    " the $rafeh offers clarification that the $alef is not consonantal, i.e."
    " does not represent a glottal stop."
)
_H_C25 = ["§6 c25: Jeremiah 7:30 ", author.unpointed("נאום/נאם")]
_C25_P01 = [
    "I don’t see any evidence of a $maqaf, whereas TV claims there is a",
    " $maqaf that is “very subtle, but noticeable.” From column 1 line 23 of ",
    author.anchor_h("page 250a", _URL_LC_F250A),
    ":",
]
_H_C26 = ["§6 c26: Neḥemiah 1:6 ", author.unpointed("פתוחות")]
_C26_P01 = [
    "This quirk is noted in ",
    author.anchor_h("$MAM", _URL_MWD_NEH_1_6),
    ", ",
    _DA_AT_MIQRA,
    ", and JCA:",
]
_H_CONCL = "Conclusion"
_CONCL_P01 = (
    "TV presents careful research on 26 quirks in μL, but has some limitations"
    " that might be improved upon if the author does similar work in the"
    " future."
)
_H_APPX = "Appendix: link to sheet"
_APPX_P01 = [
    "Here is a ",
    author.anchor_h("Google Sheet listing the 26 quirks", _URL_SHEET_OF_QUIRKS),
    " and some auxiliary information about each one.",
]
_NOTE_1 = [
    "In ",
    author.book_title("Sefarad"),
    ", vol. 84(2), July-December 2024, 1225.",
]
_NOTE_2 = [
    "BTJC is my abbreviation for ",
    author.book_title("The Biblical Text in the"),
    " Jerusalem Crown ",
    author.book_title("Edition"),
    ". That book’s title in Hebrew is ",
    author.unpointed("נוסח המקרא ב”כתר ירושלים“ ומקורותיו במסורה וכתבי היד"),
    ". It is sometimes referred to as “Breuer’s Red Book.”",
]
_NOTE_3 = (
    "Noted in the introductory section of TV called “The textual variation"
    " lists of Dotan and Breuer”."
)
_NOTE_4 = "GBS = German Bible Society, aka DBG (Deutsche Bibelgesellschaft)"
_NOTE_5 = (
    "c13 Isa. 39:1 but also see similarly commendable holistic phrasing in"
    " c15, c16, and c17 (Neḥ. 7:48, Neḥ. 11:17, and Psa. 68:27 respectively)."
)
_NOTE_6 = "Unfortunately the image from LéxATI is somewhat low-resolution."
