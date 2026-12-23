"""Write the page that opens the English edition of MAM's introduction and navigates it.

The page is gh-pages/mam-intro/index.html, and the site's index links it in place of the
chapters and excerpts that it linked until 2026-12-22, by Ben's word of that day in
doc/PLAN-english-intro.md, "One page opens the edition".

It has what Hebrew Wikisource's own opening page has, in/mam-ws-intro/root.mediawiki: the
abstract, the chapters and the appendices, in that order.  An English title leads to the page of
the edition, and a Hebrew title to Hebrew Wikisource.

THE LAYOUT AND THE WORDING are Avi Kadish's suggestions, which Ben passed on, edited, on
2026-12-23; doc/PLAN-english-intro.md, "One page opens the edition", has them in full.  The
Hebrew is on the left and the English on the right, as on the edition's other pages, and the text
is larger than theirs.  The opening sentence does not say whose the introduction is, since Avi is
not the only one who wrote it.  The abstract's two titles lead to the two Wikisources, each to the
abstract in its own language, and a line in the middle under them leads to the edition's page with
both (abstract.py).

THE CHAPTERS FOLLOW THE EDITION, which has had all of them since 2026-12-22.  A chapter's title is
its own, and if Hebrew Wikisource adds a section to it, a line says how many of its sections have
English until that one has.

NO CAVEAT stands beside a chapter's link, although its page opens with one, saying that its
translation is AI-generated and not yet reviewed by a human.  Ben, 2026-11-11, of the site's
index: "There is no need for this qualification at the index.html level; the existing
qualification if and when the reader gets to the document is fine".
"""

import json
import re

from mam_intro import edition as edition_files
from mam_intro import markup
from mb_cmn import file_io, he_wikisource_url, paths, provenance, site_links
from mb_cmn.url_percent import pct_path_component
from mb_misc import mam_attribution, mb_html
from near_aleppo import link_presentation

TITLE = "Introduction to MAM"
_HE_TITLE = "מבוא למקרא על פי המסורה"
# The page's path below the deploy root, for the site's index.
HREF = "mam-intro/index.html"
_FOLDER, _FNAME = HREF.split("/")
_HE_MIRROR = "in/mam-ws-intro"
_EN_MIRROR = "in/mam-ws-intro-en"

_CONTENTS_RE = re.compile("<קטע התחלה=פרקי המבוא/>(.*)<קטע סוף=פרקי המבוא/>", re.DOTALL)
_CONTENTS_LINK_RE = re.compile(
    r"\[\[(ויקיטקסט:מבוא למקרא על פי המסורה/[^\[\]|]+)\|([^\[\]|]+)\]\]"
)
# The rules for these are in chapter_page.css.  A row, which the page's heading is too, has the
# two columns of a chapter's headings.
_ROW_ATTR = {"class": "he-en-heading"}
_HE_ATTR = {"class": "he-side", "lang": "he", "dir": "rtl"}
_EN_ATTR = {"class": "en-side"}


def link_back():
    """The line, in both languages, by which a chapter's page leads to this one.  It is set as
    a line of the chapters' own contents lists, with the English at its left."""
    english = mb_html.anchor_h(f"{TITLE}: contents", _FNAME)
    hebrew = mb_html.anchor_h(f"{_HE_TITLE}: תוכן העניינים", _FNAME)
    sides = [mb_html.span([english], _EN_ATTR), " ", mb_html.span([hebrew], _HE_ATTR)]
    return mb_html.div(sides, {"class": "contents-line"})


def with_arrow_links(page, fname):
    """page, which is this folder's fname, with the site's arrow links (doc/html-styles.md,
    "Arrow links"), except that a footnote's callout, and the mark that leads back to it, keep
    an underline."""
    return link_presentation.apply(
        page,
        fname,
        css_href=site_links.site_href_from_folder(
            _FOLDER, f"near-aleppo/{link_presentation.STYLESHEET}"
        ),
        site_directory=_FOLDER,
        is_unmarked=lambda href: re.match("#(fn|fnref)-", href) is not None,
    )


def gen_html_file():
    """Write the page and return its path."""
    out_path = paths.gh_pages_dir() / HREF
    css_hrefs = tuple(
        site_links.site_href_from_folder(_FOLDER, target)
        for target in ("document.css", f"{_FOLDER}/style.css")
    )
    write_ctx = mb_html.WriteCtx(
        TITLE,
        str(out_path),
        css_hrefs=css_hrefs,
        body_class="wide opening",
        html_comment=provenance.generated_html_comment(__file__),
        viewport=True,
    )
    page = with_arrow_links(
        mb_html.html_text(_body(edition_files.Edition()), write_ctx), _FNAME
    )
    file_io.with_tmp_openw(out_path, {}, lambda out_fp: out_fp.write(page))
    return out_path


def _body(edition):
    hebrew_titles = _hebrew_titles()
    entries = [
        _abstract(),
        *(_chapter(edition, slug, title) for slug, title in hebrew_titles.items()),
    ]
    return [
        mb_html.heading_level_1(_both_sides(_HE_TITLE, TITLE), _ROW_ATTR),
        mb_html.para(
            [
                "This is the Introduction to MAM (Miqra according to the Masorah), written"
                " in Hebrew for ",
                mb_html.anchor_h("Hebrew Wikisource", _he_url("root")),
                ". This site adds an English translation of the chapters and the"
                " appendices. A Hebrew title below leads to Hebrew Wikisource. An English"
                " title leads to a page of this site, with the Hebrew and the English side"
                " by side. The abstract is the exception: its English title leads to"
                " English Wikisource, and the line under it leads to this site’s page with"
                " both languages.",
            ]
        ),
        mb_html.unordered_list(entries, {"class": "contents"}),
        mb_html.para(
            [
                "The Hebrew text and the English translation are under ",
                mb_html.anchor_h("CC BY-SA 4.0", mam_attribution.LICENSE_URL),
                ". Source credit goes to ",
                mb_html.anchor_h(
                    "Hebrew Wikisource", mam_attribution.ENGLISH_ATTRIBUTION_URL
                ),
                ".",
            ]
        ),
    ]


def _abstract():
    hebrew = mb_html.anchor_h("תקציר בעברית", _he_url("summary"))
    english = mb_html.anchor_h("English Abstract", _en_url("summary"))
    both = mb_html.anchor_h("Bilingual Hebrew-English Abstract", "abstract.html")
    return [
        mb_html.div(_both_sides(hebrew, english), _ROW_ATTR),
        mb_html.div([both], {"class": "both-sides"}),
    ]


def _chapter(edition, slug, hebrew_title):
    hebrew = mb_html.anchor_h(hebrew_title, _he_url(slug))
    english = mb_html.anchor_h(edition_files.english_title(slug), f"{slug}.html")
    state = _state(edition, slug)
    return [
        mb_html.div(_both_sides(hebrew, english), _ROW_ATTR),
        *([mb_html.div(state, {"class": "under-construction"})] if state else []),
    ]


def _state(edition, slug):
    """How much of a chapter of the edition has English, or None if all of it has."""
    pairs = [pair for pair in edition.pairs(slug) if pair.hebrew is not None]
    translated = sum(pair.english is not None for pair in pairs)
    if translated == len(pairs):
        return None
    return f"Partly translated: {translated} of its {len(pairs)} sections"


def _both_sides(hebrew, english):
    """The contents of a row that _ROW_ATTR sets, the Hebrew on the left and the English on the
    right."""
    return [mb_html.span([hebrew], _HE_ATTR), mb_html.span([english], _EN_ATTR)]


def _hebrew_titles():
    """Each chapter's Hebrew title, by its slug, from Hebrew Wikisource's own contents list.

    The list must be the abstract and then the edition's chapters, in the edition's order, so
    that a chapter which Hebrew Wikisource adds raises here rather than going unnoticed.
    """
    root = (paths.repo_root() / _HE_MIRROR / "root.mediawiki").read_text(
        encoding="utf-8"
    )
    links = _CONTENTS_LINK_RE.findall(_CONTENTS_RE.search(root)[1])
    expected = [
        _manifest(_HE_MIRROR)["summary"]["title"],
        *markup.CHAPTER_TITLES.values(),
    ]
    if [target for target, _label in links] != expected:
        raise ValueError(f"Hebrew Wikisource's contents list has changed: {links}")
    return dict(zip(markup.CHAPTER_TITLES, (label for _target, label in links[1:])))


def _he_url(slug):
    """The address of a page of the introduction on Hebrew Wikisource."""
    title = _manifest(_HE_MIRROR)[slug]["title"]
    return he_wikisource_url.he_page_url(title.replace(" ", "_"))


def _en_url(slug):
    """The address of a page of the introduction on English Wikisource."""
    title = _manifest(_EN_MIRROR)[slug]["title"].replace(" ", "_")
    return f"https://en.wikisource.org/wiki/{pct_path_component(title, safe='/:')}"


def _manifest(mirror):
    path = paths.repo_root() / mirror / "manifest.json"
    return json.loads(path.read_text(encoding="utf-8"))["pages"]
