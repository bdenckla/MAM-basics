"""What the UXLC has at a verse of MAM.

The UXLC numbers its verses as BHS does, and MAM otherwise in seven chapters, such as
Jeremiah 31 and the two of the Decalogue.  So a verse of MAM is a verse of the UXLC with the
same number, a verse with another number, or several verses.

The UXLC is a transcription of the Leningrad Codex.  What it has is evidence of what the codex
has, and only the codex settles it.
"""

import functools

from mb_cmn import bib_locales as tbn
from mb_cmn import hebrew_punctuation as hpu
from py_misc import vtrad_data
from py_misc import vtrad_helpers as helpers
from uxlc_misc import my_uxlc

# The kinds of a verse's elements: a word, a ketiv, a qere, and the marks between words.
WORD, KETIV, QERE = "w", "k", "q"
_MARKS = ("pe", "samekh", "reversednun")


def verse_numbers(bcvt):
    """The chapter and verse of each verse of the UXLC that has a part of a verse of MAM."""
    maprec = vtrad_data.BCV_DIC_FROM_MAM_TO_YYY[tbn.VT_BHS].get(bcvt)
    if maprec is None:
        return [tbn.bcvt_get_chnu_vrnu(bcvt)]
    return [
        tbn.cvt_get_chnu_vrnu(helpers.cvve_get_cvv(cvve))
        for cvve in maprec
        if helpers.cvve_get_type(cvve) != helpers.CVVE_TYPE_NO_CONTENTS
    ]


def elements(bcvt):
    """The elements of a verse of MAM in the UXLC, in order: the kind and the text of each
    word, ketiv and qere, and the kind of each mark, with no text."""
    chapters = _book(tbn.bcvt_get_bk39id(bcvt))
    return [
        element
        for chapter, verse in verse_numbers(bcvt)
        for element in chapters[chapter - 1][verse - 1]
    ]


def as_text(bcvt):
    """A verse of MAM in the UXLC as one line.  A ketiv, a qere and a mark stand in braces.  The
    mark of a parashah break stands at the end of the verse before the break, so the line
    begins with the marks at the end of the verse before this one, if it has any."""
    out = "".join(f"{{{kind}}} " for kind in _marks_before(bcvt))
    for kind, text in elements(bcvt):
        if kind == WORD:
            out += text if text.endswith(hpu.MAQ) else f"{text} "
        else:
            out += f"{{{' '.join(filter(None, (kind, text)))}}} "
    return out.rstrip()


def _marks_before(bcvt):
    """The marks that end the verse of the UXLC before a verse of MAM."""
    chapters = _book(tbn.bcvt_get_bk39id(bcvt))
    chapter, verse = verse_numbers(bcvt)[0]
    if verse > 1:
        before = chapters[chapter - 1][verse - 2]
    elif chapter > 1:
        before = chapters[chapter - 2][-1]
    else:
        return []
    marks = []
    for kind, _text in reversed(before):
        if kind not in _MARKS:
            break
        marks.insert(0, kind)
    return marks


@functools.cache
def _book(bk39id):
    return my_uxlc.read(bk39id, _HANDLERS)


def _word_handler(kind):
    return lambda accum, element: accum.append((kind, _own_text(element)))


def _mark_handler(kind):
    return lambda accum, _element: accum.append((kind, ""))


def _own_text(element):
    """The text of a word, without the codes of the UXLC's notes on it, its <x> elements."""
    parts = [element.text]
    for child in element:
        if child.tag == "s":  # a large, small or suspended letter
            parts.append(_own_text(child))
        elif child.tag != "x":
            raise ValueError(f"unrecognized element in a word of the UXLC: {child.tag}")
        parts.append(child.tail)
    return "".join(part.strip() for part in parts if part)


_HANDLERS = {
    **{kind: _word_handler(kind) for kind in (WORD, KETIV, QERE)},
    **{kind: _mark_handler(kind) for kind in _MARKS},
    "x": my_uxlc.handle_xc_ignore,
}
