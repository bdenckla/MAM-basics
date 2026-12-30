"""MAM's doc-notes at a verse, from the wikitext of its chapter's page.

in/mam-ws/ has the page of each chapter of MAM on Hebrew Wikisource, as the last download
left it, and section tags mark off each verse's own text there.  A doc-note, the template
נוסח, stands in that text or beside it: one on a parashah break, on the space between two
lines of poetry or on the start of a seder stands between two verses or before a chapter's
first verse, and a few stand after a book's last verse.  So a verse has here the doc-notes in
its own text and those on either side of it, each with its place.  One that stands between two
verses is given with both.

The wikitext is read as it is, and not through MAM-parsed or an edition, because it is what a
suggestion asks to change.  A gray maqaf, for one, is a template in it, which an edition may
show as it shows any maqaf.
"""

import dataclasses
import functools
import json
import re

from mb_cmn import bib_locales as tbn
from mb_cmn import hebrew_verse_numerals as hvn
from mb_cmn import parser_stage_template_schema, paths, ws_tmpl1
from mb_cmn import template_names as tmpln
from ws import ws_tmpl_n_tag_parser, ws_unparse

BEFORE = "before the verse"
WITHIN = "in the verse"
AFTER = "after the verse"

_DOC_NOTE = "נוסח"
_DOC_PART_BREAK = "ש"
_VERSE_TAG = re.compile("<קטע (?P<side>התחלה|סוף)=(?P<verse>[א-ת]{1,3})/>")

# The templates that a doc-note may have in it, for the letters of its word and of the words
# that it quotes.  First, those with text in an argument, and which argument that is.
_ARGUMENT_WITH_TEXT = {
    # The unpointed ketiv.
    **dict.fromkeys(tmpln.STD_KQ_TMPL_NAMES, 1),
    tmpln.TRIVIAL_QERE: 2,
    "כתיב ולא קרי": 1,
    # One of two ways to point or accent the same letters.
    **dict.fromkeys(tmpln.STRESS_HELPER_TMPL_NAMES, 1),
    tmpln.SILLUQ_BEFORE_METEG: 1,
    tmpln.QAMATS_VARIANT: 1,
    # A special look or sign.
    "מ:אות-ג": 1,
    "מ:אות-ק": 1,
    "מ:אות מנוקדת": 1,
    "גלגל-2": 1,
    "מודגש": 1,
    tmpln.FONT_COLOR: 2,
    # A sigil in a quotation.
    tmpln.QUOTED_SIGIL: 1,
    # A letter that a note draws attention to.
    tmpln.ATTENTION_LETTER: 1,
    # A link, whose text is its second argument.
    "מ:קישור בהערה": 2,
    "מ:קישור פנימי בהערה": 2,
}
# Then those with the same text wherever they stand.  A word that has no ketiv gives nothing,
# nor does a mark inside a word.  A space, a paseq or a gray maqaf, or a template that has no
# word of the verse, gives a space.
_TEXT = {
    "קרי ולא כתיב": "",
    "מ:כל קמץ קטן מרכא": "כל",
    **dict.fromkeys(
        (
            "מ:טעם",
            "מ:טעם ומתג באות אחת",
            tmpln.TWO_ACCENTS_OF_QUPO,
            "מ:גרש ותלישא גדולה",
            "מ:גרשיים ותלישא גדולה",
            "מ:ירושלם",
            tmpln.INVERTED_NUN,
        ),
        "",
    ),
    **dict.fromkeys(
        (*tmpln.WHITESPACE_TMPL_NAMES, "ר4", "מ:פסק", "מ:לגרמיה-2", "מ:מקף אפור"), " "
    ),
    **dict.fromkeys(
        (
            tmpln.NO_PAR_AT_STA_OF_CHAP21,
            tmpln.NO_PAR_AT_STA_OF_CHAP03,
            tmpln.NO_PAR_AT_STA_OF_WEEKLY,
            "מ:פסוק",
            "מ:סיום בטוב",
        ),
        " ",
    ),
}


@dataclasses.dataclass(frozen=True)
class DocNote:
    """A doc-note at a verse: where it stands, and its template as the parser gives it."""

    place: str
    tmpl: dict

    @property
    def wikitext(self):
        """The whole template, as its page has it."""
        return ws_unparse.unparse(self.tmpl)

    def word(self):
        """The text that the doc-note is on, with the ketiv of a ketiv/qere, and with a space
        for a gray maqaf and for a paseq."""
        return _text(_argument(self.tmpl, 1))

    def doc_parts(self):
        """The text of each doc-part, with the ketiv of any ketiv/qere template in it."""
        parts = [[]]
        for node in _argument(self.tmpl, 2):
            if ws_tmpl1.is_template_with_name(node, _DOC_PART_BREAK):
                parts.append([])
            else:
                parts[-1].append(node)
        return [_text(part).strip() for part in parts]


def has_verse(bcvt):
    """Whether MAM has the verse, a bcvt in MAM's versification."""
    book, chapter, verse = tbn.bcvt_get_bcv_triple(bcvt)
    if hvn.INT_TO_STR_DIC.get(chapter) not in _book(book):
        return False
    return verse in _chapter(book, chapter)[1]


def at_verse(bcvt):
    """The doc-notes at a verse of MAM, in the order in which its page has them."""
    assert tbn.bcvt_is_tmam(bcvt), bcvt
    book, chapter, verse = tbn.bcvt_get_bcv_triple(bcvt)
    text, spans = _chapter(book, chapter)
    start, end = spans[verse]
    previous_end = spans[verse - 1][1] if verse > 1 else 0
    next_start = spans[verse + 1][0] if verse + 1 in spans else len(text)
    pieces = (
        (BEFORE, text[previous_end:start]),
        (WITHIN, text[start:end]),
        (AFTER, text[end:next_start]),
    )
    return [
        DocNote(place, tmpl) for place, piece in pieces for tmpl in _doc_notes_in(piece)
    ]


def _argument(tmpl, number):
    """An argument of a template, without the name that some arguments have, as in 2=."""
    argument = ws_tmpl1.template_element(tmpl, number)
    if not argument or not isinstance(argument[0], str):
        return argument
    return [re.sub("^(?:[12]|ד)=", "", argument[0]), *argument[1:]]


def _text(wtseq):
    """The text of a part of a doc-note.  A template that no doc-note has had raises."""
    text = ""
    for node in wtseq:
        if isinstance(node, str):
            text += node
        elif ws_tmpl1.is_abtag(node):  # words that a doc-note quotes in angle brackets
            text += ws_unparse.unparse(node)
        else:
            name = parser_stage_template_schema.validate_parser_stage_template(node)
            if name in _ARGUMENT_WITH_TEXT:
                text += _text(_argument(node, _ARGUMENT_WITH_TEXT[name]))
            elif name in _TEXT:
                text += _TEXT[name]
            else:
                raise ValueError(f"unrecognized template in a doc-note: {name}")
    return text


def _doc_notes_in(wikitext):
    if f"{{{{{_DOC_NOTE}|" not in wikitext:
        return []
    return list(_topmost_doc_notes(ws_tmpl_n_tag_parser.parse(wikitext)))


def _topmost_doc_notes(wtseq):
    """Each doc-note that stands in no other, wherever a recognized template has it.  An
    unrecognized template raises."""
    for node in wtseq:
        if isinstance(node, str) or ws_tmpl1.is_abtag(node):
            continue
        name = parser_stage_template_schema.validate_parser_stage_template(node)
        if name == _DOC_NOTE:
            yield node
            continue
        for argument in ws_tmpl1.template_arguments(node):
            yield from _topmost_doc_notes(argument)


@functools.cache
def _book(bk39id):
    """A book of MAM: each chapter's Hebrew numeral and the lines of its page."""
    name = tbn.ordered_short_dash_full_39(bk39id)
    path = paths.in_dir() / "mam-ws" / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8"))


@functools.cache
def _chapter(bk39id, chapter):
    """The wikitext of a chapter's page, and where each verse's own text starts and ends."""
    text = "\n".join(_book(bk39id)[hvn.INT_TO_STR_DIC[chapter]])
    tags = list(_VERSE_TAG.finditer(text))
    spans = {}
    for opening, closing in zip(tags[::2], tags[1::2], strict=True):
        verse = hvn.STR_TO_INT_DIC[opening["verse"]]
        sides = opening["side"], closing["side"]
        if sides != ("התחלה", "סוף") or closing["verse"] != opening["verse"]:
            raise ValueError(f"{bk39id} {chapter}: {opening[0]} and then {closing[0]}")
        if verse != len(spans) + 1:
            raise ValueError(f"{bk39id} {chapter}: verse {verse} after {len(spans)}")
        spans[verse] = opening.end(), closing.start()
    return text, spans
