"""The edition MAM-with-engdoc: MAM-with-doc's pages, with the doc-notes in English.

By Ben's decision 347-6 of 2026-12-22 (doc/PLAN-english-doc-notes.md), the edition is at
gh-pages/MAM-with-engdoc/.  It has a page for every book.  A doc-part that is behind (behind.py) shows
its Hebrew, marked, until its English is ready: one whose Hebrew has changed, by his decision 347-3 of
the same day, and one that the data marks as untranslated, by his decision 54-4 of 2026-12-25.

mwd/mwd_write_book.py renders both editions, so the pages of the two have the same names and ids, and
differ in the doc-notes and the order of the columns alone.  By Ben's decision 348-1 of 2026-12-23, the
English is the rightmost column and the verse numbers are in the middle.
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
_BEHIND = "[The English of this is not ready.]"


def write(bk39ids):
    """Write the pages of these books.  With every book, write the index, the stylesheet and the
    list of what is behind too."""
    books = parts.read_books(bk39ids)
    items = {bk39id: data.read_book(bk39id) for bk39id in bk39ids}
    for item in items.values():
        for name, text in book_pages(item, books).items():
            _write(OUT_DIR / name, text)
    if tuple(bk39ids) != tbn.ALL_BK39_IDS:
        return
    _write(OUT_DIR / "style.css", _css())
    _write(OUT_DIR / "index.html", _index())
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
    entries = data.with_english(book["entries"])

    def part_html(bcvt, part, hebrew_html):
        own_english = parts.english_of_its_own(part)
        if own_english is not None:
            return doc_note_english.elements(own_english)
        hebrew = parts.hebrew_of(part)
        entry = entries.get((parts.cv_of(bcvt), hebrew))
        if entry is not None:
            return doc_note_english.translation(entry["en"], hebrew)
        return [
            mb_html.span_c(_BEHIND, "behind"),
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
    "“{ל} has …” says what the source {ל} has. “MAM has the same as {א}, {ל}” says that MAM"
    " has what the sources {א} and {ל} have. The Hebrew doc-notes have an equals sign for each.",
    "After a source, “{?}” marks a doubt about what it has, and “{!}” marks something"
    " unexpected.",
    "Some square brackets are in the Hebrew doc-note too, such as [after correction]. Others, in"
    " gray, hold words that only the English has, such as the translation of a quoted Masoretic"
    " note: {{added|“there is no other”}}.",
)


def _index():
    books = [mb_html.anchor_h(x, mwdu.href_for_bkid(x)) for x in tbn.ALL_BK39_IDS]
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
        mb_html.para(my_utils.intersperse(", ", books)),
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


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    file_io.with_tmp_openw(str(path), {}, lambda out_fp: out_fp.write(text))
