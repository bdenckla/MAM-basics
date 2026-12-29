"""English translations of the documentation notes on the dexi-stress-meteg FOI page.

The English is that of MAM-doc-notes-en/, found by the Hebrew of each doc-part. A row with a
doc-part that has no English there raises, so that a changed note or a new row gets a
revised translation rather than a stale one or none. The English omits the lemma, which the
row shows beside the note.

The translations are AI-generated. Claude, an AI model, wrote them on 2026-10-27, at
Ben Denckla's request, and revised them on 2026-12-22 to follow the policy of
doc/english-translation-decisions.md. No human has reviewed them yet. The page says so in
its introduction and under each translation. Remove those caveats and this paragraph only
once a human has reviewed the translations.
"""

import functools

from doc_notes_en import notes
from mam_intro import gershayim, typed_marks
from mb_misc import doc_note_english
from mb_misc import mb_html

_CAVEAT = mb_html.para(
    mb_html.emphasis("AI-generated translation, not yet reviewed by a human.")
)


def english_note(note):
    """Return the English translation of the note, a note as MAM-with-doc shows it,
    followed by the caveat that no human has reviewed the translation."""
    lemma, shown_parts = _lemma_and_parts(note)
    lacking = [shown for shown in shown_parts if shown not in _entries_as_shown()]
    if lacking:
        raise ValueError(f"MAM-doc-notes-en/ has no English for {lacking}, on {lemma}")
    part_0, *others = (
        doc_note_english.translation(english, hebrew)
        for hebrew, english in map(_entries_as_shown().get, shown_parts)
    )
    if others:
        return (*part_0, mb_html.unordered_list(others), _CAVEAT)
    return (*part_0, _CAVEAT)


def _lemma_and_parts(note):
    """The note's lemma and its parts, as strings. A note is a span of its lemma, a
    space, a span of its part 0 and, if it has other parts, a list of those."""
    if len(note) not in (3, 4) or note[1] != " ":
        raise ValueError(f"unexpected note: {note!r}")
    lemma = _string(note[0], "span", {"class": "mam-doc-lemma"})
    parts = [_string(note[2], "span", {"class": "mam-doc-part-0"})]
    if len(note) == 4:
        parts.extend(_string(item, "li") for item in _items(note[3]))
    return lemma, tuple(parts)


def _items(parts_list):
    """The items of the list of a note's other parts."""
    if not (
        _is_element(parts_list, "ul", {"class": "mam-doc-parts"})
        and parts_list["contents"]
    ):
        raise ValueError(f"unexpected list of a note's parts: {parts_list!r}")
    return parts_list["contents"]


def _string(element, tag, attr=None):
    """The one string that the element, a tag element with attr, holds."""
    if not (
        _is_element(element, tag, attr)
        and len(element["contents"]) == 1
        and isinstance(element["contents"][0], str)
    ):
        raise ValueError(f"unexpected {tag} in a note: {element!r}")
    return element["contents"][0]


def _is_element(obj, tag, attr):
    keys = {"_htel_tag", "contents"} | ({"attr"} if attr else set())
    return (
        mb_html.is_htel(obj)
        and set(obj) == keys
        and mb_html.htel_get_tag(obj) == tag
        and obj.get("attr") == attr
    )


@functools.cache
def _entries_as_shown():
    """The Hebrew and the English of the doc-parts of the books that the page's rows are in,
    by the Hebrew as MAM-with-doc shows it. A page has true gershayim, a true geresh and
    guillemets for what is typed, and the data does not."""
    by_hebrew = notes.english_by_hebrew("Psalms", "Proverbs", "Job")
    return {
        typed_marks.true_in(gershayim.true_in(hebrew)): (hebrew, english)
        for hebrew, english in by_hebrew.items()
    }
