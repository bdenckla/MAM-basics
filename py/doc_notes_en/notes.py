"""Single doc-notes, for a page that shows one in English: MAM's Hebrew now, and its English from
MAM-doc-notes-en/.

A doc-part that has no English raises, so a page whose doc-note's Hebrew changes fails until the
English is revised, rather than show English that is out of date.  One that the data marks as
untranslated has none.
"""

from dataclasses import dataclass

from doc_notes_en import data, parts
from mb_misc import doc_note_english


@dataclass(frozen=True)
class DocNote:
    """A doc-note: its place, and the Hebrew of each of its doc-parts, with the text of its
    English or None."""

    place: str
    lemma: str
    hebrew: tuple[str, ...]
    _english: tuple[str | None, ...]

    def english(self, index):
        """The text of the English of one of the doc-parts."""
        if self._english[index] is None:
            raise ValueError(
                f"MAM-doc-notes-en/ has no English of {self.place} {self.hebrew[index]!r}"
            )
        return self._english[index]

    def translations(self):
        """The elements of the English of each doc-part."""
        return [
            doc_note_english.translation(self.english(index), hebrew)
            for index, hebrew in enumerate(self.hebrew)
        ]


def on(bk39id, cv, *lemmas):
    """The doc-notes on these lemmas in a verse, one for each lemma."""
    doc_parts = parts.doc_parts(bk39id, parts.read_books((bk39id,)))
    entries = data.with_english(data.read_book(bk39id)["entries"])
    found = []
    for lemma in lemmas:
        hebrew = tuple(x.he for x in doc_parts if (x.cv, x.lemma) == (cv, lemma))
        if not hebrew:
            raise ValueError(f"no doc-note on {lemma!r} in {bk39id} {cv}")
        in_english = tuple(
            entries[cv, x]["en"] if (cv, x) in entries else None for x in hebrew
        )
        found.append(DocNote(f"{bk39id} {cv}", lemma, hebrew, in_english))
    return found


def english_by_hebrew(*bk39ids):
    """The English of every entry of some books, by its Hebrew alone, which checks.py lets have
    only one English, for a page that has a doc-part's Hebrew without its verse."""
    entries = [x for bk39id in bk39ids for x in data.read_book(bk39id)["entries"]]
    return {x["he"]: x["en"] for x in entries if x["en"] is not None}
