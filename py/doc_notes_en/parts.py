"""MAM's doc-parts as they stand in MAM-with-doc.

A DOC-NOTE is one note of MAM's, on one target in one verse, and a DOC-PART one of the parts that the
``ש`` template separates in it.  This module renders a book as MAM-with-doc does and gives each of
its doc-parts, with its Hebrew as the plain text that the English data is keyed by
(MAM-doc-notes-en/README.md).
"""

from dataclasses import dataclass

from mb_cmn import bib_locales as tbn
from mb_cmn import paths, str_defs
from mb_cmn import read_books_from_mam_parsed_plus as plus
from mwd import mwd_write_book
from py_misc import mam_doc_utils, trivial_qere_to_doc
from render_wt import render_element as renel
from render_wt import render_wikitext

# The rows of a verse, in MAM-with-doc's order.
_PLACES = ("verse", "vaf_next_cp", "good_ending")
_SPACES = {
    "ren-tag-thin-space": str_defs.THSP,
    "ren-tag-no-break-space": str_defs.NBSP,
}
# The constructs of mb_misc/doc_note_english.py for the markup that a doc-part may have.
_MARKUP = {
    "mam-letter-large": "{{big:{}}}",
    "mam-letter-small": "{{small:{}}}",
    "mam-letter-attention": "{{attention:{}}}",
    "mam-font-color-gray": "{{gray:{}}}",
    "mam-bold": "'''{}'''",
    "mam-quoted-sigil": "{{{}}}",
}


@dataclass(frozen=True)
class DocPart:
    """One doc-part: its place, the lemma of its doc-note, and its Hebrew."""

    bk39id: str
    cv: str
    # The numbers, from 0, of its doc-note in the verse and of itself in the doc-note.
    note: int
    index: int
    lemma: str
    # None for a doc-part that needs no entry in the data.
    he: str | None
    # The English of a doc-part that the edition makes itself, from a trivial ketiv/qere, or that
    # is empty; otherwise None.
    own_english: str | None


def read_books(bk39ids):
    """MAM-parsed plus's books, as doc_parts takes them."""
    return plus.read_parsed_plus_bk39s(bk39ids, paths.mam_parsed_path())


def doc_parts(bk39id, books):
    """Each doc-part of a book, in the order in which MAM-with-doc shows them."""
    found = []
    rendered = render_wikitext.render(
        bk39id, books, mwd_write_book.RENOPTS_MAM_WITH_DOC, {}
    )
    for bcvt, veraf in rendered.items():
        docs = veraf.map_over(mam_doc_utils.extract_docs)
        in_verse = [doc for place in _PLACES for doc in getattr(docs, place) or ()]
        for note, doc in enumerate(in_verse):
            for index, part in enumerate(doc["doc_parts"]):
                own_english = english_of_its_own(part)
                found.append(
                    DocPart(
                        bk39id,
                        cv_of(bcvt),
                        note,
                        index,
                        _text(doc["doc_lemma"]),
                        hebrew_of(part) if own_english is None else None,
                        own_english,
                    )
                )
    return found


def cv_of(bcvt):
    """A verse's chapter and verse as the data has them, such as 1:2."""
    return "%d:%d" % tbn.bcvt_get_chnu_vrnu(bcvt)


def english_of_its_own(part):
    """The English of a rendered doc-part that needs no entry in the data, or None."""
    text = _text(part)
    return "" if not text else trivial_qere_to_doc.english(text)


def hebrew_of(part):
    """A rendered doc-part's Hebrew as the data has it: plain text, with its rare markup in the
    constructs of the English."""
    if isinstance(part, str):
        return part
    if isinstance(part, (list, tuple)):
        return "".join(map(hebrew_of, part))
    tag = renel.get_ren_el_tag(part)
    if tag in _SPACES:
        return _SPACES[tag]
    contents = hebrew_of(renel.get_ren_el_contents(part))
    if tag == "mam-anchor":
        href = renel.get_ren_el_attr(part)["href"]
        if set(contents) & set("[]") or set(href) & set("() "):
            raise ValueError(f"a link that the constructs cannot have: {part!r}")
        return f"[{contents}]({href})"
    if tag in _MARKUP:
        return _MARKUP[tag].format(contents)
    raise ValueError(f"a doc-part with the unknown tag {tag!r}")


def _text(node):
    """The text of a lemma or a doc-part, with no trace of its markup."""
    if isinstance(node, str):
        return node
    if isinstance(node, (list, tuple)):
        return "".join(map(_text, node))
    tag = renel.get_ren_el_tag(node)
    if tag in _SPACES:
        return _SPACES[tag]
    return _text(renel.get_ren_el_contents(node) or "")
