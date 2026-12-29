"""The body of gh-pages/wlc/accgram/ps17v14-mam-doc-notes.html, an English rendering of MAM's
four documentation notes on Psalms 17:14.  accgram/ps17v14_doc_notes.py writes the page.

The English is that of MAM-doc-notes-en/, and the page shows the English alone.

The page was hand-authored HTML once, and then a JSON sidecar (issue wlc-utils#33) and
literal htels in this module.  The policy of 2026-12-22 for the notes' English,
doc/english-translation-decisions.md, replaced those.
"""

from accgram import accgram_site
from accgram.almost_errors_html_shared import link, unpointed
from doc_notes_en import notes
from py_html import wlc_utils_html as H

TITLE = "MAM documentation notes on Psalms 17:14 — translation"

# The lemma of each note.
_LEMMAS = (
    "מִ֥מְﬞתִֽים־יָדְךָ֨\N{THIN SPACE}׀",
    "מִֽמְﬞתִ֬ים",
    "יִשְׂבְּע֥וּ",
    "לְעוֹלְלֵיהֶֽם",
)


def _note(number, note):
    part_0, *others = map(tuple, note.translations())
    lemma_span = H.span(note.lemma, {"class": "lemma", "lang": "hbo"})
    return (
        H.heading_level_2((f"Note {number} — on ", lemma_span)),
        H.para(part_0),
        H.unordered_list(tuple(others)),
    )


def body():
    """The elements of the page's body."""
    return (
        H.heading_level_1("MAM documentation notes on Psalms 17:14 (translated)"),
        H.para(
            (
                "An English rendering of the four MAM ",
                unpointed("נוסח"),
                " (text-variant) documentation notes on this verse, one per chanted word."
                " Manuscript sigils and the technical names of accents and marks are in"
                " Hebrew, as in the notes, and hovering over one shows its meaning or its"
                " transliteration. The notes have an equals sign where this rendering has"
                " “has”, and the implicit subject “MAM” is supplied wherever a note begins"
                " with that sign. Beside a source, “!” marks surprise and “?” marks doubt."
                " Source: ",
                link(
                    "MAM-with-doc, Psalms 17:14",
                    accgram_site.href("MAM-with-doc/D1-Psalms.html#c17v14"),
                ),
                ".",
            ),
            {"class": "note-lead"},
        ),
        *(
            element
            for number, note in enumerate(notes.on("Psalms", "17:14", *_LEMMAS), 1)
            for element in _note(number, note)
        ),
    )
