"""Write the page that opens the English edition of MAM's introduction and navigates it.

The page is gh-pages/mam-intro/index.html, and the site's index links it in place of the
chapters and excerpts that it linked until 2026-12-22, by Ben's word of that day in
doc/PLAN-english-intro.md, "One page opens the edition".

It has what Hebrew Wikisource's own opening page has, in/mam-ws-intro/root.mediawiki: the
abstract, the chapters and the appendices, in that order.  An English title leads to the page of
the edition, once a chapter has one, and a Hebrew title to Hebrew Wikisource.  The abstract has
its page from the start, since Avi Kadish has written it in both languages (abstract.py).

THE CHAPTERS FOLLOW THE EDITION.  Nothing here changes when a chapter joins: its title is then
its own, its page is linked, and until every section has English a line says how many have.
What changes by hand is EXCERPTS, which its comment describes.
"""

import json
import re

from author_site.entries import Anchor
from mam_intro import edition as edition_files
from mam_intro import markup
from mb_author import author
from mb_cmn import file_io, he_wikisource_url, paths, provenance, site_links
from mb_misc import mam_attribution, mb_html
from near_aleppo import link_presentation

TITLE = "Introduction to MAM"
_HE_TITLE = "מבוא למקרא על פי המסורה"
# The page's path below the deploy root, for the site's index.
HREF = "mam-intro/index.html"
_FOLDER, _FNAME = HREF.split("/")
_HE_MIRROR = "in/mam-ws-intro"

# The passages of the introduction that this site translated before the edition, by the chapter
# that each is from: its title, copied from its page, and its path below the deploy root.
# Whoever brings a passage into its chapter's English makes the old address lead to the section
# there, by decision 328-4 of doc/PLAN-english-intro.md, and takes the passage off this list.
# py/tests/test_site_index_links.py compares each title with its page's.
EXCERPTS = {
    "ch2": (
        Anchor("Gray maqaf", "MAM-with-doc/misc/he_ws_intro_to_mam_gray_maqaf_1.html"),
        Anchor(
            "Paseq and legarmeh", "MAM-with-doc/misc/he_ws_intro_to_mam_pasleg.html"
        ),
        Anchor(
            "Qamats qatan", "MAM-with-doc/misc/he_ws_intro_to_mam_qamats_qatan.html"
        ),
    ),
    # No caveat beside the first of these: its page opens with its own, saying that its
    # translation is AI-generated and not yet reviewed by a human.  Ben, 2026-11-11, of the
    # site's index: "There is no need for this qualification at the index.html level; the
    # existing qualification if and when the reader gets to the document is fine".  This page
    # gives the edition's chapters no caveat for the same reason.
    "ch3": (
        Anchor(
            "The געיה marks in MAM",
            "MAM-with-doc/misc/he_ws_intro_to_mam_gaya_text.html",
        ),
        Anchor(
            "Missing Sections in the Aleppo Codex \N{EM DASH} Torah",
            "aleppo/missing_sections_torah.html",
        ),
    ),
    "ch4": (
        Anchor(
            "Missing Sections in the Aleppo Codex \N{EM DASH} Prophets and Writings",
            "aleppo/missing_sections_nakh.html",
        ),
    ),
}

# The English title of each chapter until the chapter joins the edition with its own.
_TITLES_BEFORE_JOINING = {
    "ch1": "Chapter 1. General introduction",
    "ch2": "Chapter 2. Designing the Bible for the reader",
    "ch3": "Chapter 3. Establishing the text of the Torah",
    "ch5": "Chapter 5. Establishing the text of the Prophets and Writings: the places"
    " extant in the Aleppo Codex",
    "appendices": "Appendices",
}

_CONTENTS_RE = re.compile("<קטע התחלה=פרקי המבוא/>(.*)<קטע סוף=פרקי המבוא/>", re.DOTALL)
_CONTENTS_LINK_RE = re.compile(
    r"\[\[(ויקיטקסט:מבוא למקרא על פי המסורה/[^\[\]|]+)\|([^\[\]|]+)\]\]"
)
_HEBREW_WORD_RE = re.compile("([א-ת]+)")
# The rule for such a line is in chapter_page.css, for the chapters' own contents lists.
_LINE_ATTR = {"class": "contents-line"}


def link_back():
    """The line, in both languages, by which a chapter's page leads to this one."""
    sides = f"{TITLE}: contents", f"{_HE_TITLE}: תוכן העניינים"
    links = (mb_html.anchor_h(text, _FNAME) for text in sides)
    return mb_html.div(_both_sides(*links), _LINE_ATTR)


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
        body_class="wide",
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
        mb_html.heading_level_1(_both_sides(TITLE, _HE_TITLE), _LINE_ATTR),
        mb_html.para(
            [
                "This is Avi Kadish’s Introduction to MAM (Miqra according to the"
                " Masorah), written in Hebrew for ",
                mb_html.anchor_h("Hebrew Wikisource", _he_url("root")),
                ". This site is adding an English translation, chapter by chapter. An"
                " English title below leads to a chapter’s English, with the Hebrew beside"
                " it. A Hebrew title leads to Hebrew Wikisource.",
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
    english = mb_html.anchor_h("Abstract", "abstract.html")
    return [
        _line(english, "תקציר", "summary"),
        _note("Avi Kadish wrote both the Hebrew and the English"),
    ]


def _chapter(edition, slug, hebrew_title):
    joined = slug in edition_files.CHAPTERS
    english = (
        mb_html.anchor_h(edition_files.english_title(slug), f"{slug}.html")
        if joined
        else _TITLES_BEFORE_JOINING[slug]
    )
    state = _state(edition, slug) if joined else "Not yet translated"
    return [
        _line(english, hebrew_title, slug),
        *([_note(state)] if state else []),
        *([_excerpts(EXCERPTS[slug])] if slug in EXCERPTS else []),
    ]


def _state(edition, slug):
    """How much of a chapter of the edition has English, or None if all of it has."""
    pairs = [pair for pair in edition.pairs(slug) if pair.hebrew is not None]
    translated = sum(pair.english is not None for pair in pairs)
    if translated == len(pairs):
        return None
    return f"Partly translated: {translated} of its {len(pairs)} sections"


def _line(english, hebrew_title, slug):
    """A title in both languages, the Hebrew leading to Hebrew Wikisource."""
    hebrew = mb_html.anchor_h(hebrew_title, _he_url(slug))
    return mb_html.div(_both_sides(english, hebrew), _LINE_ATTR)


def _both_sides(english, hebrew):
    """The contents of a line that _LINE_ATTR sets, the English at its left and the Hebrew
    at its right."""
    he_attr = {"class": "he-side", "lang": "he", "dir": "rtl"}
    return [
        mb_html.span([english], {"class": "en-side"}),
        " ",
        mb_html.span([hebrew], he_attr),
    ]


def _note(text):
    return mb_html.div(text, {"class": "under-construction"})


def _excerpts(anchors):
    links = [
        mb_html.anchor_h(
            _isolated(anchor.text),
            site_links.site_href_from_folder(_FOLDER, anchor.href),
        )
        for anchor in anchors
    ]
    separated = [part for link in links for part in ("; ", link)][1:]
    label = "Excerpts" if len(links) > 1 else "Excerpt"
    return mb_html.div([f"{label} translated earlier: ", *separated])


def _isolated(text):
    """text with each unpointed Hebrew word in it isolated for its direction."""
    return [
        author.unpointed(part) if _HEBREW_WORD_RE.fullmatch(part) else part
        for part in _HEBREW_WORD_RE.split(text)
        if part
    ]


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
        _manifest()["summary"]["title"],
        *markup.CHAPTER_TITLES.values(),
    ]
    if [target for target, _label in links] != expected:
        raise ValueError(f"Hebrew Wikisource's contents list has changed: {links}")
    return dict(zip(markup.CHAPTER_TITLES, (label for _target, label in links[1:])))


def _he_url(slug):
    title = _manifest()[slug]["title"]
    return he_wikisource_url.he_page_url(title.replace(" ", "_"))


def _manifest():
    path = paths.repo_root() / _HE_MIRROR / "manifest.json"
    return json.loads(path.read_text(encoding="utf-8"))["pages"]
