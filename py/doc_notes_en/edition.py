"""The edition MAM-with-engdoc: MAM-with-doc's pages, with the doc-notes in English.

By Ben's decisions 347-3 and 347-6 of 2026-12-22 (doc/PLAN-english-doc-notes.md), the edition is at
gh-pages/MAM-with-engdoc/, and a book has its page there once every one of its doc-parts has
English.  After that, a doc-part whose Hebrew changes shows its new Hebrew, marked, until its
English is revised.  mwd/mwd_write_book.py renders both editions, so the pages of the two have the
same names and ids, and differ in the doc-notes and the order of the columns alone.  By Ben's decision
348-1 of 2026-12-23, the English is the rightmost column and the verse numbers are in the middle.
"""

from pathlib import Path

from doc_notes_en import behind, data, parts
from mb_cmn import bib_locales as tbn
from mb_cmn import file_io, my_utils, paths, provenance
from mb_misc import doc_note_english, mb_html
from mwd import mwd_write_book as mwdwb
from mwd import mwd_write_index_dot_html as mwdwidh
from py_misc import mwd_utils as mwdu
from py_misc import ren_html_from_ren_el_mapping as hfrm

TITLE = "MAM with English doc-notes"
OUT_DIR = paths.repo_root() / "gh-pages" / "MAM-with-engdoc"
_MAM_WITH_DOC = "../MAM-with-doc/"
_CSS_SOURCE = Path(__file__).with_name("edition.css")
_CSS_HREFS = (f"{_MAM_WITH_DOC}two_col_style.css", "style.css")
_GENERATOR = "py/main_mam_with_engdoc.py"
_KEY_TITLE = "How to read a doc-note"
_KEY_ID = "key"
_KEY_LINK = (" ", mb_html.anchor_h(_KEY_TITLE, f"index.html#{_KEY_ID}"), ".")


def write(bk39ids):
    """Write the pages of the finished books among these.  With every book, write the index, the
    stylesheet and the list of what is behind too."""
    books = parts.read_books(bk39ids)
    items = {bk39id: data.read_book(bk39id) for bk39id in bk39ids}
    finished = [bk39id for bk39id, item in items.items() if item["finished"]]
    for bk39id in finished:
        for name, text in book_pages(items[bk39id], books).items():
            _write(OUT_DIR / name, text)
    if tuple(bk39ids) != tbn.ALL_BK39_IDS:
        return
    _write(OUT_DIR / "style.css", _css())
    _write(OUT_DIR / "index.html", _index(finished))
    behind.write(
        [behind.item(items[x], parts.doc_parts(x, books)) for x in bk39ids], _GENERATOR
    )


def book_pages(book, books):
    """The text of a book's page, and of its page of big docs if it has one, by name."""
    bk39id = book["book"]
    presentation = mwdu.DocPresentation(
        _part_html(book),
        _MAM_WITH_DOC,
        {"lang": "en", "dir": "ltr"},
        {"class": "lemma", "lang": "hbo", "dir": "rtl"},
        docs_on_right=True,
    )
    names = mwdu.filename_for_bkid(bk39id), mwdu.filename_for_bkid_for_bido(bk39id)
    _survey, pages = mwdwb.render_book(
        (TITLE, _CSS_HREFS, bk39id),
        books,
        names,
        mwdwb.RENOPTS_MAM_WITH_DOC,
        hfrm.HT_TAC_FOR_RT_FOR_MAM_WITH_DOC,
        banner=_caveat(*_KEY_LINK),
        banner_for_bido=_caveat(*_KEY_LINK),
        doc_presentation=presentation,
    )
    return pages


def _part_html(book):
    english = {(x["cv"], x["he"]): x["en"] for x in book["entries"]}

    def part_html(bcvt, part, hebrew_html):
        own_english = parts.english_of_its_own(part)
        if own_english is not None:
            return doc_note_english.elements(own_english)
        hebrew = parts.hebrew_of(part)
        text = english.get((parts.cv_of(bcvt), hebrew))
        if text is not None:
            return doc_note_english.translation(text, hebrew)
        return [
            mb_html.span_c(
                "[This Hebrew is new or changed. Its English is not ready.]", "behind"
            ),
            " ",
            mb_html.bdi(hebrew_html, {"lang": "hbo", "dir": "rtl"}),
        ]

    return part_html


def _caveat(*more):
    return mb_html.para(
        [
            mb_html.emphasis("AI-generated English translation."),
            " The translation awaits human review.",
            *more,
        ],
        {"class": "ai-caveat"},
    )


def _css():
    comment = provenance.generated_html_comment(_GENERATOR)
    return f"/* {comment} */\n{_CSS_SOURCE.read_text(encoding='utf-8')}"


# The key to the notation, in the constructs of doc_note_english.py.
_KEY = (
    "The colored Hebrew that opens a doc-note is the word or words that it is about. It is a link"
    " to the same place in MAM with doc, which has the doc-note in Hebrew.",
    "Hebrew letters and abbreviations such as {א}, {ל} and {מג״ה} are manuscripts and editions."
    " Point at one to see its name.",
    "Technical terms are in Hebrew, such as $gaya. Point at one to see it in Latin letters.",
    "“{ל} = …” says what the source {ל} has. “MAM = {א}, {ל}” says that MAM has what the"
    " sources {א} and {ל} have.",
    "After a source, “{?}” marks a doubt about what it has, and “{!}” marks something"
    " unexpected.",
)


def _index(finished):
    unfinished = [x for x in tbn.ALL_BK39_IDS if x not in finished]
    sigla_href = f"{_MAM_WITH_DOC}sigil-decoding.html"
    contents = [
        mb_html.heading_level_1(TITLE),
        mwdwidh.license_para(),
        _caveat(),
        mb_html.para(
            [
                "This is the edition ",
                mb_html.anchor_h("MAM with doc", f"{_MAM_WITH_DOC}index.html"),
                ", with its doc-notes in English. MAM’s doc-notes say what manuscripts and"
                " editions have where they differ, and why MAM has what it has.",
            ]
        ),
        mb_html.heading_level_2("Books"),
        mb_html.para(
            [
                "The doc-notes of these books are in English: ",
                *_links(finished, ""),
                ".",
            ]
        ),
        mb_html.para(
            [
                "These books are not translated yet. Their links lead to MAM with doc, whose"
                " doc-notes are in Hebrew: ",
                *_links(unfinished, _MAM_WITH_DOC),
                ".",
            ]
        ),
        mb_html.heading_level_2(_KEY_TITLE, {"id": _KEY_ID}),
        mb_html.unordered_list([doc_note_english.elements(x) for x in _KEY]),
        mb_html.para(
            [
                mb_html.anchor_h("Sigil decoding", sigla_href),
                " explains the manuscripts and editions at more length.",
            ]
        ),
    ]
    write_ctx = mb_html.WriteCtx(
        TITLE,
        "index.html",
        head_style=mwdwidh.INDEX_STYLE,
        css_hrefs=_CSS_HREFS,
        html_comment=provenance.generated_html_comment(_GENERATOR),
    )
    return mb_html.html_text(contents, write_ctx)


def _links(bk39ids, base):
    links = [mb_html.anchor_h(x, base + mwdu.href_for_bkid(x)) for x in bk39ids]
    return my_utils.intersperse(", ", links)


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    file_io.with_tmp_openw(str(path), {}, lambda out_fp: out_fp.write(text))
