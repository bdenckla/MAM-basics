"""Differential check: a verse's links for text about its doc-notes open where they should.

mb_cmn.verse_external_links.mam_with_doc_notes_url learns from a book's page of MAM-with-doc
which of its verses have their doc-notes on the book's second page, the one for long doc-notes,
and mam_with_engdoc_notes_url learns the same from MAM-with-engdoc, the English edition.
This check reads the second pages instead.  For every verse of the 39 books, the address must
name the page that has the verse's doc-notes and an id on that page.  On a second page it must
also have the words of the verse's heading, which no other verse there has.

The verse's address on Wikisource is compared with the one that the pages of MAM's Introduction
get from mam_intro.verse_refs.
"""

import re
from urllib.parse import unquote

import pytest

from mam_intro import verse_refs
from mb_cmn import bib_locales as tbn
from mb_cmn import paths
from mb_cmn import verse_external_links as vel
from mb_cmn.site_links import SITE_URL
from verse_evidence import named_verses

_VERSE_RE = re.compile(r'<td\b[^>]* id="c(\d+)v(\d+)"')
_LONG_DOC_NOTE_RE = re.compile(r'id="c(\d+)v(\d+)doc(\d+)"')
_ENTRY_START = '<div style="max-width: 40em" lang="hbo" dir="rtl">\n<p>'
_BUILDERS = {
    "MAM-with-doc": vel.mam_with_doc_notes_url,
    "MAM-with-engdoc": vel.mam_with_engdoc_notes_url,
}


def _page(edition, name):
    return paths.gh_pages_dir() / edition / f"{name}.html"


def _verses(edition, book_name):
    """The chapter and verse of each verse on a book's page."""
    text = _page(edition, book_name).read_text(encoding="utf-8")
    return [(int(ch), int(vr)) for ch, vr in _VERSE_RE.findall(text)]


def _long_doc_note_headings(edition, book_name):
    """The heading of each verse on a book's page of long doc-notes, if it has such a page."""
    page = _page(edition, f"{book_name}-big-doc")
    if not page.exists():
        return {}
    headings = {}
    for entry in page.read_text(encoding="utf-8").split(_ENTRY_START)[1:]:
        ids = [tuple(map(int, found)) for found in _LONG_DOC_NOTE_RE.findall(entry)]
        chapter, verse, _number = ids[0]
        assert ids == [(chapter, verse, 1 + at) for at in range(len(ids))]
        headings[chapter, verse] = entry.partition("</p>")[0]
    assert headings and len(set(headings.values())) == len(headings), page
    return headings


@pytest.mark.parametrize("edition", _BUILDERS)
def test_doc_note_link_opens_where_the_doc_notes_show(edition):
    n_long = 0
    for bk39id in tbn.ALL_BK39_IDS:
        name = tbn.ordered_short_dash_full_39(bk39id)
        verses = _verses(edition, name)
        headings = _long_doc_note_headings(edition, name)
        assert verses and headings.keys() <= set(verses), name
        n_long += len(headings)
        for chapter, verse in verses:
            place = f"{name}.html#c{chapter}v{verse}"
            if heading := headings.get((chapter, verse)):
                place = f"{name}-big-doc.html#c{chapter}v{verse}doc1:~:text={heading}"
            url = _BUILDERS[edition](bk39id, chapter, verse)
            assert unquote(url) == f"{SITE_URL}{edition}/{place}"
    assert n_long, "no verse has long doc-notes: has the pages' markup changed?"


def test_wikisource_link_is_the_one_that_the_introduction_has():
    for bk39id in tbn.ALL_BK39_IDS:
        name = tbn.ordered_short_dash_full_39(bk39id)
        for chapter, verse in _verses("MAM-with-doc", name):
            reference = named_verses.as_english(tbn.mk_bcvtmam(bk39id, chapter, verse))
            url = vel.wikisource_verse_url(bk39id, chapter, verse)
            assert url == verse_refs.href(reference), reference
